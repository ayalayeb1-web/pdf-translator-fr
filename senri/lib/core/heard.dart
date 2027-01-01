// Compares what the recogniser understood with what the learner was expected to say.
// It tells which words were understood. It is not a pronunciation score.
import 'dart:math';

class Heard {
  static const _numbers = {
    'de': ['null', 'eins', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn', 'elf', 'zwölf'],
    'es': ['cero', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce'],
    'it': ['zero', 'uno', 'due', 'tre', 'quattro', 'cinque', 'sei', 'sette', 'otto', 'nove', 'dieci', 'undici', 'dodici'],
  };
  static const _plain = {'ä': 'a', 'ö': 'o', 'ü': 'u', 'ß': 'ss', 'á': 'a', 'à': 'a', 'é': 'e', 'è': 'e', 'í': 'i', 'ì': 'i', 'ó': 'o', 'ò': 'o', 'ú': 'u', 'ù': 'u', 'ñ': 'n'};

  static String _norm(String word, String lang) {
    var w = word.toLowerCase().replaceAll(RegExp(r'[^\p{L}\p{N}]', unicode: true), '');
    final n = int.tryParse(w);
    final names = _numbers[lang];
    if (n != null && names != null && n < names.length) w = names[n]; // "9 Uhr" is "neun Uhr"
    return w.split('').map((c) => _plain[c] ?? c).join();
  }

  static List<String> _words(String s, String lang) => s.split(RegExp(r'\s+')).map((w) => _norm(w, lang)).where((w) => w.isNotEmpty).toList();

  /// 0…1, ignoring case, accents, punctuation and word breaks ("Stern Apotheke" = "Sternapotheke").
  static double similarity(String a, String b, String lang) => _ratio(_words(a, lang).join(), _words(b, lang).join());

  static double _ratio(String a, String b) {
    if (a.isEmpty || b.isEmpty) return a == b ? 1 : 0;
    var prev = List.generate(b.length + 1, (i) => i);
    for (var i = 1; i <= a.length; i++) {
      final row = [i];
      for (var j = 1; j <= b.length; j++) {
        row.add([row[j - 1] + 1, prev[j] + 1, prev[j - 1] + (a[i - 1] == b[j - 1] ? 0 : 1)].reduce(min));
      }
      prev = row;
    }
    return 1 - prev.last / max(a.length, b.length);
  }

  /// Which of [options] was said, or null when none is close enough or two are equally close.
  static int? match(String heard, List<String> options, String lang) {
    final scores = [for (final o in options) similarity(heard, o, lang)];
    final order = List.generate(options.length, (i) => i)..sort((a, b) => scores[b].compareTo(scores[a]));
    if (order.isEmpty || scores[order[0]] < 0.65) return null;
    if (order.length > 1 && scores[order[0]] - scores[order[1]] < 0.02) return null;
    return order[0];
  }

  /// Each word of [expected], and whether it was understood (in the right order, small differences allowed).
  static List<(String, bool)> words(String expected, String heard, String lang) {
    final shown = expected.split(RegExp(r'\s+')).where((w) => _norm(w, lang).isNotEmpty).toList();
    final a = [for (final w in shown) _norm(w, lang)], b = _words(heard, lang);
    bool same(int i, int j) => a[i].length <= 3 ? a[i] == b[j] : _ratio(a[i], b[j]) >= 0.75;
    final best = List.generate(a.length + 1, (_) => List.filled(b.length + 1, 0));
    for (var i = a.length - 1; i >= 0; i--) {
      for (var j = b.length - 1; j >= 0; j--) {
        best[i][j] = same(i, j) ? best[i + 1][j + 1] + 1 : max(best[i + 1][j], best[i][j + 1]);
      }
    }
    final joined = b.join();
    final out = <(String, bool)>[];
    var j = 0;
    for (var i = 0; i < a.length; i++) {
      while (j < b.length && !same(i, j) && best[i][j + 1] == best[i][j]) {
        j++;
      }
      final hit = j < b.length && same(i, j);
      if (hit) j++;
      out.add((shown[i], hit || a[i].length > 5 && joined.contains(a[i])));
    }
    return out;
  }
}
