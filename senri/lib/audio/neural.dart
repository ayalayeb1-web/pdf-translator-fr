// Offline neural speech: natural voices (Supertonic 3) and speech recognition (Parakeet v3),
// run by sherpa-onnx in a background isolate. No internet, no account, no API key.
//
// The models are large, so they ship in a separate one-time installer ("Senri-Voix", see
// installer/senri-voix.iss). Without it, Senri keeps using the Windows voices.
import 'dart:async';
import 'dart:io';
import 'dart:isolate';

import 'package:path/path.dart' as p;
import 'package:sherpa_onnx/sherpa_onnx.dart' as so;

class Neural {
  Neural._(this._send, this._cache);
  final SendPort _send;
  final Directory _cache;
  final _pending = <int, Completer<Object?>>{};
  final _wavs = <String, String>{}; // request → generated file
  int _next = 0;

  /// The clearest of the model's ten voices: each read test sentences that the recogniser understood best.
  static const voices = {'Senri Clara': 4, 'Senri Léa': 2, 'Senri Paul': 9, 'Senri Max': 6};

  /// Languages the recogniser understands (it has no Japanese).
  static const _hears = {'de', 'es', 'it'};
  static bool hears(String lang) => _hears.contains(lang);

  static Directory? locate() {
    final local = Platform.environment['LOCALAPPDATA'];
    final dirs = [
      Platform.environment['SENRI_MODELS'],
      if (local != null) p.join(local, 'Senri-Voix'),
      p.join(p.dirname(Platform.resolvedExecutable), 'voix'),
    ];
    for (final d in dirs.nonNulls) {
      if (File(p.join(d, 'tts', 'vocoder.int8.onnx')).existsSync() && File(p.join(d, 'asr', 'encoder.int8.onnx')).existsSync()) return Directory(d);
    }
    return null;
  }

  /// Null when the voice pack is not installed or cannot be loaded.
  static Future<Neural?> start() async {
    final models = locate();
    if (models == null) return null;
    final inbox = ReceivePort();
    final ready = Completer<SendPort?>();
    Neural? self;
    inbox.listen((m) {
      if (m is SendPort) {
        ready.complete(m);
      } else if (m is (int, Object?, String?)) {
        final c = self?._pending.remove(m.$1);
        m.$3 == null ? c?.complete(m.$2) : c?.completeError(StateError(m.$3!));
      } else if (!ready.isCompleted) {
        ready.complete(null); // the isolate died while loading
      }
    });
    await Isolate.spawn(_worker, (inbox.sendPort, models.path), onError: inbox.sendPort);
    final port = await ready.future.timeout(const Duration(seconds: 60), onTimeout: () => null);
    if (port == null) return null;
    return self = Neural._(port, await Directory.systemTemp.createTemp('senri-voix-'));
  }

  Future<Object?> _ask(List<Object?> request) {
    final id = _next++;
    final c = _pending[id] = Completer<Object?>();
    _send.send([id, ...request]);
    return c.future;
  }

  /// Generates [text] and returns the path of a WAV file. [speed] 1 is the natural pace.
  Future<String> synthesize(String text, {required String lang, required int voice, double speed = 1}) async {
    final key = '$lang|$voice|$speed|$text';
    final known = _wavs[key];
    if (known != null) return known;
    final out = p.join(_cache.path, '${_wavs.length}-$_next.wav');
    await _ask(['tts', text, lang, voice, speed, out]);
    return _wavs[key] = out;
  }

  /// Loads the recogniser ahead of the first answer (it takes a few seconds and about 1 GB of memory).
  Future<void> prepareToListen() => _ask(['load']);

  /// What was said in a WAV recording (empty when nothing was understood).
  Future<String> transcribe(String wav) async => await _ask(['asr', wav]) as String;
}

void _worker((SendPort, String) args) {
  final (out, dir) = args;
  so.initBindings();
  String tts(String f) => p.join(dir, 'tts', f);
  String asr(String f) => p.join(dir, 'asr', f);
  final threads = (Platform.numberOfProcessors ~/ 2).clamp(1, 4);
  final voice = so.OfflineTts(so.OfflineTtsConfig(
    model: so.OfflineTtsModelConfig(
      supertonic: so.OfflineTtsSupertonicModelConfig(
        durationPredictor: tts('duration_predictor.int8.onnx'),
        textEncoder: tts('text_encoder.int8.onnx'),
        vectorEstimator: tts('vector_estimator.int8.onnx'),
        vocoder: tts('vocoder.int8.onnx'),
        ttsJson: tts('tts.json'),
        unicodeIndexer: tts('unicode_indexer.bin'),
        voiceStyle: tts('voice.bin'),
      ),
      numThreads: threads,
      debug: false,
    ),
  ));
  so.OfflineRecognizer? ears;
  so.OfflineRecognizer listen() => ears ??= so.OfflineRecognizer(so.OfflineRecognizerConfig(
        model: so.OfflineModelConfig(
          transducer: so.OfflineTransducerModelConfig(encoder: asr('encoder.int8.onnx'), decoder: asr('decoder.int8.onnx'), joiner: asr('joiner.int8.onnx')),
          tokens: asr('tokens.txt'),
          modelType: 'nemo_transducer',
          numThreads: threads,
          debug: false,
        ),
      ));

  final inbox = ReceivePort();
  out.send(inbox.sendPort);
  inbox.listen((m) {
    final id = (m as List)[0] as int;
    try {
      Object? result;
      switch (m[1]) {
        case 'tts':
          final audio = voice.generateWithConfig(
            text: m[2] as String,
            config: so.OfflineTtsGenerationConfig(sid: m[4] as int, speed: m[5] as double, numSteps: 8, extra: {'lang': m[3] as String, 'num_steps': 8}),
          );
          if (audio.samples.isEmpty || !so.writeWave(filename: m[6] as String, samples: audio.samples, sampleRate: audio.sampleRate)) throw StateError('no audio');
        case 'load':
          listen();
        case 'asr':
          final wave = so.readWave(m[2] as String);
          if (wave.samples.isEmpty) throw StateError('unreadable recording');
          final stream = listen().createStream();
          stream.acceptWaveform(samples: wave.samples, sampleRate: wave.sampleRate);
          listen().decode(stream);
          result = listen().getResult(stream).text.trim();
          stream.free();
      }
      out.send((id, result, null));
    } catch (e) {
      out.send((id, null, '$e'));
    }
  });
}
