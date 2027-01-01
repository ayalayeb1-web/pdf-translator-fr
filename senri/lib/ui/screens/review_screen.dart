// Spaced-repetition reviews: an overview of the schedule, and the review session itself.
import 'dart:async';
import 'dart:math';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../../content/models.dart';
import '../../core/app_state.dart';
import '../../core/practice.dart';
import '../../core/srs.dart';
import '../theme.dart';
import '../widgets.dart';

class ReviewScreen extends StatelessWidget {
  const ReviewScreen({super.key});
  @override
  Widget build(BuildContext context) {
    final app = AppScope.of(context);
    final p = context.pal;
    final boxes = List.filled(Srs.intervals.length, 0);
    for (final c in app.cards) {
      boxes[c.box]++;
    }
    final now = DateTime.now();
    final tomorrow = app.cards.where((c) => c.due.isAfter(now) && c.due.isBefore(now.add(const Duration(days: 1)))).length;
    const boxNames = ['Nouveau', '1 j', '3 j', '1 sem', '2 sem', '5 sem', '3 mois'];
    return PageFrame(
      eyebrow: 'Répétition espacée',
      title: 'Révisions',
      subtitle: 'Chaque mot revient juste avant que vous ne l’oubliiez. Une erreur le ramène au début et le fait revenir dans 10 minutes.',
      children: [
        Reveal(
          index: 0,
          child: Panel(
            padding: const EdgeInsets.all(28),
            child: Row(children: [
              Ring(value: app.cards.isEmpty ? 0 : 1 - app.dueCount / app.cards.length, size: 110, stroke: 10, child: Column(mainAxisSize: MainAxisSize.min, children: [
                Text('${app.dueCount}', style: context.text.displaySmall),
                Text('à revoir', style: context.text.bodySmall),
              ])),
              const SizedBox(width: 28),
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(app.dueCount > 0 ? '${app.dueCount} carte${app.dueCount > 1 ? 's' : ''} vous attend${app.dueCount > 1 ? 'ent' : ''}' : 'Tout est à jour', style: context.text.headlineMedium),
                  const SizedBox(height: 6),
                  Text(
                    app.cards.isEmpty ? 'Terminez une leçon : ses mots et ses phrases entreront automatiquement dans vos révisions.' : '$tomorrow de plus dans les prochaines 24 h · ${app.cards.length} cartes au total · ${app.masteredCount} maîtrisées',
                    style: context.text.bodyMedium!.copyWith(color: p.inkSoft),
                  ),
                ]),
              ),
              Btn(label: 'Commencer', icon: Icons.play_arrow_rounded, large: true, onPressed: app.dueCount > 0 ? app.startReview : null),
            ]),
          ),
        ),
        const SizedBox(height: 20),
        Reveal(
          index: 1,
          child: Panel(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              const Eyebrow('Répartition par intervalle'),
              const SizedBox(height: 18),
              SizedBox(
                height: 150,
                child: Row(crossAxisAlignment: CrossAxisAlignment.end, children: [
                  for (var i = 0; i < boxes.length; i++)
                    Expanded(
                      child: Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                        Text('${boxes[i]}', style: context.text.labelMedium),
                        const SizedBox(height: 4),
                        TweenAnimationBuilder<double>(
                          tween: Tween(begin: 0, end: app.cards.isEmpty ? 0 : boxes[i] / app.cards.length),
                          duration: Duration(milliseconds: 420 + i * 60),
                          curve: Tokens.ease,
                          builder: (_, v, _) => Container(
                            margin: const EdgeInsets.symmetric(horizontal: 10),
                            height: 4 + 100 * v,
                            decoration: BoxDecoration(color: i >= Srs.masteredBox ? p.success : p.accent.withValues(alpha: 0.3 + i * 0.12), borderRadius: BorderRadius.circular(6)),
                          ),
                        ),
                        const SizedBox(height: 6),
                        Text(boxNames[i], style: context.text.labelSmall),
                      ]),
                    ),
                ]),
              ),
            ]),
          ),
        ),
      ],
    );
  }
}

/// One review question. No options: the learner types the answer.
class _Card {
  _Card({required this.id, required this.label, required this.prompt, required this.answer, required this.audio, this.options = const [], this.item, this.sub = '', this.audible = false});
  final String id, label, prompt, answer, audio, sub;
  final List<String> options;
  final Item? item;
  final bool audible; // the audio is the question, not the answer: it may play before answering
  bool get typed => options.isEmpty;
}

class ReviewSession extends StatefulWidget {
  const ReviewSession({super.key});
  @override
  State<ReviewSession> createState() => _ReviewSessionState();
}

class _ReviewSessionState extends State<ReviewSession> {
  List<_Card> queue = [];
  int i = 0, right = 0, done = 0;
  String? picked;
  AnswerCheck? result;
  final typed = TextEditingController();
  final typedFocus = FocusNode(debugLabel: 'review-typed');
  bool loading = true;
  final focus = FocusNode();
  final watch = Stopwatch()..start();
  Timer? t;

  AppState get app => AppScope.read(context);

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) => _load());
  }

  @override
  void dispose() {
    t?.cancel();
    focus.dispose();
    typedFocus.dispose();
    typed.dispose();
    super.dispose();
  }

  void _load() {
    final rnd = Random();
    final now = DateTime.now();
    final due = app.cards.where((c) => !c.due.isAfter(now)).toList()
      ..sort((a, b) => a.lapses != b.lapses ? b.lapses.compareTo(a.lapses) : a.due.compareTo(b.due));
    final items = app.course.items;
    final sentences = app.course.reviewExercises;
    // wrong options come from words already met, or from the current level at the very beginning
    final met = [for (final c in app.wordCards) ?items[c.itemId]];
    final pool = met.length >= 8 ? met : app.level.lessons.expand((l) => l.items).toList();
    final cards = <_Card>[];
    for (final (n, c) in due.take(30).indexed) {
      final ex = sentences[c.itemId];
      if (ex != null) {
        cards.add(ex.write != null
            ? _Card(id: c.itemId, label: 'Écrivez-le', prompt: ex.meaning, answer: ex.sentence, audio: ex.sentence)
            : _Card(id: c.itemId, label: 'Complétez la phrase', prompt: ex.fill!.replaceAll('＿', '____'), sub: ex.meaning, answer: ex.answer!, options: [...ex.options]..shuffle(rnd), audio: ex.sentence));
        continue;
      }
      final it = items[c.itemId]!;
      // known words must be produced, not just recognised (Japanese answers need an IME: choice only)
      final write = c.box >= 2 && app.lang != 'ja' && it.meaning.isNotEmpty;
      final reverse = write || n.isOdd && it.meaning.isNotEmpty;
      final answer = reverse ? it.term : it.meaning;
      final others = (pool.map((x) => reverse ? x.term : x.meaning).where((x) => x != answer && x.isNotEmpty).toSet().toList()..shuffle(rnd)).take(3);
      cards.add(_Card(
        id: c.itemId,
        label: reverse ? 'Comment dit-on ?' : 'Que signifie ?',
        prompt: reverse ? it.meaning : it.term,
        answer: answer,
        audio: it.term,
        options: write ? const [] : ([answer, ...others]..shuffle(rnd)),
        item: it,
        audible: !reverse,
      ));
    }
    setState(() {
      queue = cards;
      loading = false;
    });
    _show();
  }

  void _show() {
    typed.clear();
    final c = i < queue.length ? queue[i] : null;
    if (c != null && c.typed) {
      WidgetsBinding.instance.addPostFrameCallback((_) => typedFocus.requestFocus());
    } else {
      focus.requestFocus();
    }
    if (c != null && c.audible) app.speech.speak(c.audio);
  }

  Future<void> _pick(String o) async {
    if (picked != null) return;
    final c = queue[i];
    final res = c.typed ? AnswerCheck.check(o, c.answer, lang: app.lang) : AnswerCheck(o == c.answer);
    setState(() {
      picked = o;
      result = res;
      done++;
      if (res.correct) right++;
    });
    focus.requestFocus();
    await app.store.grade(app.lang, c.id, res.correct);
    if (!res.correct) await app.store.logMistake(app.lang, c.id, c.prompt, o, c.answer);
    if (!c.audible) app.speech.speak(c.audio);
    if (res.correct && app.autoAdvance) t = Timer(Duration(milliseconds: res.note == null ? 800 : 1800), _next);
  }

  void _next() {
    t?.cancel();
    if (picked == null) return;
    setState(() {
      i++;
      picked = null;
    });
    if (i >= queue.length) {
      app.store.addActivity(app.lang, xp: right, seconds: watch.elapsed.inSeconds);
    } else {
      _show();
    }
  }

  KeyEventResult _key(FocusNode n, KeyEvent e) {
    if (e is! KeyDownEvent) return KeyEventResult.ignored;
    if (e.logicalKey == LogicalKeyboardKey.escape) {
      _close();
      return KeyEventResult.handled;
    }
    if (i >= queue.length) return KeyEventResult.ignored;
    if (e.logicalKey == LogicalKeyboardKey.enter || e.logicalKey == LogicalKeyboardKey.numpadEnter) {
      queue[i].typed && picked == null ? _pick(typed.text) : _next();
      return KeyEventResult.handled;
    }
    if (typedFocus.hasFocus) return KeyEventResult.ignored;
    if (e.logicalKey == LogicalKeyboardKey.space) {
      if (queue[i].audible || picked != null) app.speech.speak(queue[i].audio);
      return KeyEventResult.handled;
    }
    final d = [LogicalKeyboardKey.digit1, LogicalKeyboardKey.digit2, LogicalKeyboardKey.digit3, LogicalKeyboardKey.digit4].indexOf(e.logicalKey);
    if (d >= 0 && d < queue[i].options.length) {
      _pick(queue[i].options[d]);
      return KeyEventResult.handled;
    }
    return KeyEventResult.ignored;
  }

  void _close() {
    if (done > 0 && i < queue.length) app.store.addActivity(app.lang, xp: right, seconds: watch.elapsed.inSeconds);
    app.closeReview();
  }

  @override
  Widget build(BuildContext context) {
    final p = context.pal;
    if (loading) return const Center(child: CircularProgressIndicator());
    final finished = i >= queue.length;
    return Focus(
      focusNode: focus,
      autofocus: true,
      onKeyEvent: _key,
      child: Column(children: [
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 28, vertical: 14),
          decoration: BoxDecoration(border: Border(bottom: BorderSide(color: p.line))),
          child: Row(children: [
            IconBtn(icon: Icons.close_rounded, tooltip: 'Terminer (Échap)', onTap: _close),
            const SizedBox(width: 16),
            Expanded(child: Bar(value: queue.isEmpty ? 1 : i / queue.length, height: 8)),
            const SizedBox(width: 16),
            Text('${min(i + 1, queue.length)} / ${queue.length}', style: context.text.labelMedium),
          ]),
        ),
        Expanded(
          child: AnimatedSwitcher(
            duration: Tokens.base,
            child: finished
                ? Center(
                    key: const ValueKey('done'),
                    child: Column(mainAxisSize: MainAxisSize.min, children: [
                      Ring(value: done == 0 ? 0 : right / done, size: 120, stroke: 10, color: p.success, child: Text('$right/$done', style: context.text.headlineMedium)),
                      const SizedBox(height: 24),
                      Text(queue.isEmpty ? 'Rien à réviser pour l’instant' : 'Révision terminée', style: context.text.displaySmall),
                      const SizedBox(height: 8),
                      Text('Les cartes ratées reviendront dans 10 minutes ; les autres s’espacent.', style: context.text.bodyMedium!.copyWith(color: p.inkSoft)),
                      const SizedBox(height: 28),
                      Btn(label: 'Terminer', large: true, onPressed: _close),
                    ]),
                  )
                : _cardView(context, queue[i]),
          ),
        ),
      ]),
    );
  }

  Widget _cardView(BuildContext context, _Card c) {
    final p = context.pal;
    final answer = c.answer;
    final ok = result?.correct ?? false;
    return SingleChildScrollView(
      key: ValueKey('card-$i'),
      padding: const EdgeInsets.fromLTRB(40, 56, 40, 40),
      child: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 820),
          child: Column(children: [
            Eyebrow(c.label),
            const SizedBox(height: 22),
            WordTarget(
              text: c.audio,
              item: c.item,
              source: 'Révisions',
              child: Text(c.prompt, textAlign: TextAlign.center, style: c.audible ? context.text.displayLarge : context.text.displaySmall),
            ),
            if (c.sub.isNotEmpty) ...[const SizedBox(height: 8), Text('« ${c.sub} »', textAlign: TextAlign.center, style: context.text.bodyLarge!.copyWith(color: p.inkSoft))],
            if (picked != null && (c.item?.hint ?? '').isNotEmpty) ...[const SizedBox(height: 8), Text(c.item!.hint, style: context.text.bodyLarge!.copyWith(color: p.inkSoft))],
            if (c.audible || picked != null) ...[const SizedBox(height: 14), SpeakButtons(c.audio)],
            if (picked != null && (c.item?.example ?? '').isNotEmpty) ...[const SizedBox(height: 12), WordExample(c.item!, centered: true)],
            const SizedBox(height: 36),
            if (c.typed) ...[
              TypedAnswer(controller: typed, focusNode: typedFocus, enabled: picked == null, onSubmitted: _pick),
              const SizedBox(height: 20),
              if (picked == null)
                Btn(label: 'Vérifier', shortcut: 'Entrée', onPressed: () => _pick(typed.text))
              else
                Text(ok ? (result!.note ?? 'Exact') : 'Réponse attendue : $answer', textAlign: TextAlign.center, style: context.text.titleLarge!.copyWith(color: ok ? p.success : p.danger)),
            ] else LayoutBuilder(builder: (context, cons) {
              final w = (cons.maxWidth - 14) / 2;
              return Wrap(spacing: 14, runSpacing: 14, children: [
                for (final (k, o) in c.options.indexed)
                  SizedBox(
                    width: w,
                    child: Panel(
                      padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 16),
                      onTap: picked == null ? () => _pick(o) : null,
                      color: picked == null ? null : (o == answer ? p.successSoft : o == picked ? p.dangerSoft : null),
                      border: picked == null ? null : (o == answer ? p.success : o == picked ? p.danger : null),
                      radius: Tokens.rMd,
                      child: Row(children: [
                        KeyCap('${k + 1}'),
                        const SizedBox(width: 14),
                        Expanded(child: Text(o, style: c.audible ? context.text.titleMedium : context.text.headlineSmall)),
                      ]),
                    ),
                  ),
              ]);
            }),
            const SizedBox(height: 28),
            if (picked != null && (!ok || !app.autoAdvance)) Btn(label: 'Continuer', shortcut: 'Entrée', onPressed: _next),
          ]),
        ),
      ),
    );
  }
}
