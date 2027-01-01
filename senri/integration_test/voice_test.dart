// Needs the voice pack (SENRI_MODELS). Every line of a German scene is spoken by Senri's own voice,
// understood by its own recogniser, and answered through the dialogue screen.
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:senri/app.dart';
import 'package:senri/audio/neural.dart';
import 'package:senri/core/app_state.dart';
import 'package:senri/main.dart' show bootstrap;
import 'package:senri/platform/desktop.dart';
import 'package:senri/ui/screens/dialogues_screen.dart';

import 'flow.dart';

void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  testWidgets('a German conversation, spoken and understood offline', (t) async {
    expect(Neural.locate(), isNotNull, reason: 'voice pack missing');
    final desktop = await Desktop.init();
    late AppState state;
    await t.runAsync(() async {
      state = await bootstrap(desktop, inMemory: true);
      await state.set('lang', 'de');
      await state.set('onboarded', '1');
      await state.load();
    });
    final ears = state.speech.neural!;
    expect(state.speech.voicesFor('de-DE').first.neural, isTrue);
    await t.pumpWidget(RepaintBoundary(key: shotKey, child: SenriApp(minSplash: Duration.zero, boot: () async => state)));
    await waitFor(t, () => find.byType(Scaffold).evaluate().isNotEmpty);
    await settle(t);

    final d = state.dialogues.first;
    state.activeDialogue = d;
    // ignore: invalid_use_of_protected_member, invalid_use_of_visible_for_testing_member
    state.notifyListeners();
    await settle(t);
    bool done() => find.text('SCÈNE TERMINÉE').evaluate().isNotEmpty;
    bool myTurn() => find.text('1 · 2 · 3').evaluate().isNotEmpty;
    final answers = [for (final x in d.turns) if (x.mine) x.choices.firstWhere((c) => c.ok).text];
    for (final (i, text) in answers.indexed) {
      await waitFor(t, myTurn, tries: 400);
      await settle(t, 3);
      final screen = t.state(find.byType(DialoguePlayer)) as dynamic;
      if (i == 0) {
        await shot(t, 'v1-reponse-orale');
        await screen.answer('Guten Morgen, zwei'); // half an answer: the missing words are named
        await settle(t, 3);
        expect(find.textContaining('À redire'), findsOneWidget);
        await shot(t, 'v2-mots-a-redire');
      }
      final heard = await t.runAsync(() async => ears.transcribe(await ears.synthesize(text, lang: 'de', voice: Neural.voices.values.last)));
      // ignore: avoid_print
      print('VOICE said "$text" heard "$heard"');
      await screen.answer(heard!);
      await settle(t, 3);
    }
    await waitFor(t, done, tries: 400);
    expect(done(), isTrue);
    await shot(t, 'v3-bilan');
    final marker = Platform.environment['SENRI_TEST_OK'];
    if (marker != null) File(marker).writeAsStringSync('passed');
  });
}
