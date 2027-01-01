// End-to-end scenario shared by the widget test (headless) and the integration test
// (real Windows/Linux window): onboarding → first lesson → result → every section.
import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:senri/app.dart';
import 'package:senri/content/models.dart';
import 'package:senri/core/app_state.dart';
import 'package:senri/core/srs.dart';
import 'package:senri/main.dart';
import 'package:senri/platform/desktop.dart';

Future<void> settle(WidgetTester t, [int frames = 12]) async {
  for (var i = 0; i < frames; i++) {
    await t.pump(const Duration(milliseconds: 100));
  }
}

/// Lets real asynchronous work (SQLite, platform channels) finish until [done] holds.
Future<void> waitFor(WidgetTester t, bool Function() done, {int tries = 60}) async {
  for (var i = 0; i < tries && !done(); i++) {
    await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 50)));
    await t.pump(const Duration(milliseconds: 50));
  }
}

Future<void> tapText(WidgetTester t, String text) async {
  final f = find.text(text);
  expect(f, findsWidgets, reason: 'missing "$text"');
  await t.ensureVisible(f.first);
  await t.tap(f.first, warnIfMissed: false);
  await settle(t);
}

final _shotKey = GlobalKey();

/// Saves a PNG of the app when SENRI_SHOTS points to a folder (used to review the real UI).
Future<void> shot(WidgetTester t, String name) async {
  final dir = Platform.environment['SENRI_SHOTS'];
  if (dir == null) return;
  await t.runAsync(() async {
    final b = _shotKey.currentContext!.findRenderObject()! as RenderRepaintBoundary;
    final img = await b.toImage(pixelRatio: 1);
    final data = await img.toByteData(format: ui.ImageByteFormat.png);
    await File('$dir/$name.png').writeAsBytes(data!.buffer.asUint8List());
  });
}

Future<AppState> runFlow(WidgetTester t, {required Desktop desktop}) async {
  late AppState state;
  await t.pumpWidget(RepaintBoundary(
    key: _shotKey,
    child: SenriApp(
      minSplash: Duration.zero,
      boot: () async => state = await bootstrap(desktop, inMemory: true),
    ),
  ));
  for (var i = 0; i < 60 && find.text('Quelle langue voulez-vous apprendre ?').evaluate().isEmpty; i++) {
    await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 100)));
    await t.pump(const Duration(milliseconds: 50));
  }
  expect(find.text('Quelle langue voulez-vous apprendre ?'), findsOneWidget);

  // ---- onboarding
  await shot(t, '01-onboarding-langue');
  final flowLang = Platform.environment['SENRI_FLOW_LANG'] ?? 'es';
  await tapText(t, const {'es': 'Espagnol · Español', 'it': 'Italien · Italiano', 'ja': 'Japonais · 日本語', 'de': 'Allemand · Deutsch'}[flowLang]!);
  await tapText(t, 'Continuer');
  await tapText(t, 'Je débute');
  await tapText(t, 'Continuer');
  await tapText(t, 'Voyager');
  await tapText(t, 'Continuer');
  await tapText(t, '10 minutes');
  await shot(t, '02-onboarding-rythme');
  await tapText(t, 'Commencer ma première leçon');
  await waitFor(t, () => state.activeLesson != null);
  await settle(t);
  expect(state.activeLesson, isNotNull);
  final teachesWords = state.activeLesson!.items.isNotEmpty; // German starts with a sounds lesson
  expect(state.lang, flowLang);

  // ---- lesson: discover, then practise until the result screen
  await shot(t, '03-lecon-decouverte');
  await tapText(t, 'Pratiquer');
  await settle(t);
  await shot(t, '04-lecon-exercice');
  var shotFeedback = false;
  for (var i = 0; i < 120 && find.text('LEÇON TERMINÉE').evaluate().isEmpty; i++) {
    final field = find.byType(TextField);
    if (find.text('Continuer').evaluate().isNotEmpty) {
      await t.tap(find.text('Continuer').first, warnIfMissed: false);
    } else if (field.evaluate().isNotEmpty) {
      await t.enterText(field.first, 'hola');
      await t.testTextInput.receiveAction(TextInputAction.done);
    } else {
      await t.sendKeyEvent(LogicalKeyboardKey.digit1);
    }
    await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 60)));
    await settle(t, 3);
    if (!shotFeedback && find.text('Pas tout à fait').evaluate().isNotEmpty) {
      shotFeedback = true;
      await shot(t, '05-lecon-correction');
    }
    await settle(t, 11);
    await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 30)));
  }
  await waitFor(t, () => state.completed.isNotEmpty);
  await settle(t);
  expect(find.text('LEÇON TERMINÉE'), findsOneWidget);
  await shot(t, '06-lecon-resultat');
  expect(state.completed.length, 1, reason: 'lesson stored in SQLite');
  if (teachesWords) expect(state.cards, isNotEmpty, reason: 'items scheduled for review');
  await tapText(t, 'Retour');

  // ---- every section through the keyboard shortcuts
  Future<void> ctrl(LogicalKeyboardKey k) async {
    await t.sendKeyDownEvent(LogicalKeyboardKey.controlLeft);
    await t.sendKeyEvent(k);
    await t.sendKeyUpEvent(LogicalKeyboardKey.controlLeft);
    await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 150)));
    await settle(t);
  }

  expect(find.text('CONTINUER MON APPRENTISSAGE'), findsOneWidget);
  await shot(t, '07-aujourdhui');
  await ctrl(LogicalKeyboardKey.digit2);
  expect(state.section, Section.path);
  expect(find.text('A2'), findsWidgets);
  await shot(t, '08-parcours');

  // ---- a full dialogue scene, answered with the keyboard
  await ctrl(LogicalKeyboardKey.digit3);
  expect(state.section, Section.dialogues);
  await shot(t, '08b-dialogues');
  await t.tap(find.text(state.dialogues.first.title).first, warnIfMissed: false);
  await settle(t);
  expect(state.activeDialogue, isNotNull);
  var dlgShot = false;
  bool done() => find.text('SCÈNE TERMINÉE').evaluate().isNotEmpty;
  bool choicesShown() => find.text('1 · 2 · 3').evaluate().isNotEmpty;
  for (var i = 0; i < 40 && !done(); i++) {
    // like a real user: wait (in real time) until the partner has spoken and the replies appear
    await waitFor(t, () => choicesShown() || done(), tries: 400);
    if (done()) break;
    await settle(t, 3);
    if (!dlgShot && find.byIcon(Icons.lightbulb_outline_rounded).evaluate().isNotEmpty) {
      dlgShot = true;
      await shot(t, '08c-dialogue-correction');
    }
    await t.sendKeyEvent(const [LogicalKeyboardKey.digit3, LogicalKeyboardKey.digit2, LogicalKeyboardKey.digit1][i % 3]);
    await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 150)));
    await settle(t, 4);
  }
  await waitFor(t, () => state.completed.keys.any((k) => k.startsWith('dlg:')));
  await settle(t);
  expect(find.text('SCÈNE TERMINÉE'), findsOneWidget);
  await shot(t, '08d-dialogue-bilan');
  await t.sendKeyEvent(LogicalKeyboardKey.enter);
  await settle(t);
  expect(state.activeDialogue, isNull);

  await ctrl(LogicalKeyboardKey.digit4);
  expect(find.text('Révisions'), findsWidgets);
  await shot(t, '09-revisions');
  await ctrl(LogicalKeyboardKey.digit5);
  expect(find.text('Mon vocabulaire'), findsWidgets);
  await shot(t, '10-vocabulaire');
  await ctrl(LogicalKeyboardKey.digit6);
  expect(find.text('Écouter · s’enregistrer · comparer'), findsOneWidget);
  await shot(t, '11-speaking-lab');
  await tapText(t, 'Accent');
  expect(find.text('Exemples à écouter et imiter'), findsOneWidget);
  await shot(t, '11b-coach-accent');
  await ctrl(LogicalKeyboardKey.comma);
  expect(find.text('Paramètres'), findsWidgets);
  await shot(t, '12-parametres');
  await ctrl(LogicalKeyboardKey.digit1);

  // ---- command palette
  await ctrl(LogicalKeyboardKey.keyK);
  expect(find.byType(TextField), findsOneWidget);
  await t.enterText(find.byType(TextField), 'hola');
  await settle(t);
  expect(find.text('hola'), findsWidgets);
  await shot(t, '13-recherche');
  await t.sendKeyEvent(LogicalKeyboardKey.escape);
  await settle(t);
  return state;
}

/// Review session in German: a known word is typed, a grammar sentence is completed, a new word is recognised.
Future<void> runReview(WidgetTester t, AppState state) async {
  final started = DateTime.now();
  late SrsCard word, sentence, fresh;
  late Exercise ex;
  await t.runAsync(() async {
    await state.store.resetLanguage('de');
    await state.switchLanguage('de');
    await state.set('auto', '0');
    final ids = state.course.items.keys.toList();
    final e = state.course.reviewExercises.entries.firstWhere((e) => e.value.fill != null);
    ex = e.value;
    word = SrsCard(itemId: ids[0], box: 2, due: started.subtract(const Duration(days: 3)));
    sentence = SrsCard(itemId: e.key, box: 1, due: started.subtract(const Duration(days: 2)));
    fresh = SrsCard(itemId: ids[1], box: 1, due: started.subtract(const Duration(days: 1)));
    for (final c in [word, sentence, fresh]) {
      await state.store.saveCard('de', c);
    }
    await state.refresh();
  });
  expect(state.dueCount, 3);
  state.startReview();
  await settle(t);

  Future<void> next(String shotName) async {
    await waitFor(t, () => find.text('Continuer').evaluate().isNotEmpty);
    await settle(t);
    await shot(t, shotName);
    await tapText(t, 'Continuer');
  }

  await shot(t, 'review-typed');
  await t.enterText(find.byType(TextField), state.item(word.itemId)!.term);
  await tapText(t, 'Vérifier');
  await next('review-typed-ok');
  expect(find.text('COMPLÉTEZ LA PHRASE'), findsOneWidget);
  await tapText(t, ex.answer!);
  await next('review-sentence');
  await tapText(t, state.item(fresh.itemId)!.meaning);
  await next('review-choice');
  expect(find.text('3/3'), findsOneWidget);
  await tapText(t, 'Terminer');
  await waitFor(t, () => state.dueCount == 0);
  final after = {for (final c in state.cards) c.itemId: c.box};
  expect(after, {word.itemId: 3, sentence.itemId: 2, fresh.itemId: 2});
}
