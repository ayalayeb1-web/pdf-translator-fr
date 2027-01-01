import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:senri/core/heard.dart';

void main() {
  test('a spoken answer is matched despite digits, accents and word breaks', () {
    const o = ['Ja, ich habe um neun Uhr einen Termin.', 'Nein, ich bin ein Termin.'];
    expect(Heard.match('Ja, ich habe um 9 Uhr einen Termin.', o, 'de'), 0);
    expect(Heard.match('ja ich hab um neun uhr ein termin', o, 'de'), 0);
    expect(Heard.match("J'ai chabonné terme.", o, 'de'), isNull);
    expect(Heard.match('', o, 'de'), isNull);
  });

  test('missed words are named', () {
    final w = Heard.words('Guten Morgen, zwei Brötchen, bitte.', 'Guten Morgen, zwei bitte', 'de');
    expect([for (final (t, ok) in w) if (!ok) t], ['Brötchen,']);
    expect(Heard.words('Stern-Apotheke', 'Stern Apotheke', 'de').single.$2, isTrue);
  });

  test('every scripted answer, said perfectly, selects itself', () {
    final all = jsonDecode(File('assets/content/dialogues.json').readAsStringSync()) as Map<String, dynamic>;
    final bad = <String>[];
    for (final lang in ['de', 'es', 'it']) {
      for (final d in all[lang] as List) {
        for (final t in (d['turns'] as List).where((t) => t['choices'] != null)) {
          final o = [for (final c in t['choices'] as List) c['text'] as String];
          for (var i = 0; i < o.length; i++) {
            if (Heard.match(o[i], o, lang) != i) bad.add('$lang ${o[i]}');
          }
        }
      }
    }
    expect(bad, isEmpty);
  });
}
