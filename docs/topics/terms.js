// SSTIM 0.22.0, TechniqueScheme. CC BY 4.0. See README.md and scripts/topic_terms.py.
const techniques = [
  {
    "label": "40 Hz Auditory Gamma Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techGamma40Auditory",
    "definition": "Auditory stimulation at 40 Hz — 40 Hz clicks, amplitude-modulated tones, or noise — delivered with the defining objective of modulating gamma-band neural oscillatory dynamics, associated with the GENUS research lineage.",
    "path": "terms/8c15166ee1b7e652346ac6ad6d3335c5c95a21f4d0156c5ed8bd5eb2e8e80a5e.json"
  },
  {
    "label": "Acoustic Startle / Reflex Protocol",
    "iri": "https://w3id.org/sstim/vocab#techAcousticStartle",
    "definition": "Intense, abrupt sounds (with or without a prepulse) used to elicit and probe the acoustic startle reflex and sensorimotor gating.",
    "path": "terms/ba3d0030ebb73709948ad76918fd53580ea7f8711decd8aa25e903aa0c0e491a.json"
  },
  {
    "label": "Amplitude-Modulated Tone/Noise Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techAmplitudeModulation",
    "definition": "A carrier tone or noise whose amplitude (loudness) is sinusoidally modulated at a target rate. The canonical stimulus for evoking auditory steady-state responses at the modulation frequency.",
    "path": "terms/83a35c3f215de8115a18d0e829569ecc2c0a3fbbc388638ec9cfbf89875c2a56.json"
  },
  {
    "label": "ASMR-Like Micro-Texture Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techASMR",
    "definition": "Whisper-like textures, close foley, brushing, and tapping sounds intended to evoke an autonomous sensory meridian response.",
    "path": "terms/5615d8ae38dbc0991785bf009e52b383c7b1cacafd59291516e3e3b4757783ab.json"
  },
  {
    "label": "Audio-Tactile Entrainment",
    "iri": "https://w3id.org/sstim/vocab#techAudioTactile",
    "definition": "An auditory pulse train (isochronic, monaural, or binaural) and a vibrotactile pulse delivered in phase at the same target rate, so hearing and touch are driven together. Cross-modal: auditory and somatosensory steady-state responses plus multisensory integration.",
    "path": "terms/e699663877d716f13755d9084252db159ed3680b48e0bbbbc35b2ceac06f4d83.json"
  },
  {
    "label": "Audiovisual Entrainment",
    "iri": "https://w3id.org/sstim/vocab#techAudiovisualEntrainment",
    "definition": "Light and sound pulsed at the same target rate (the classic 'mind machine' / AVE configuration), so auditory and visual driving reinforce one another. Cross-modal: it engages auditory and visual steady-state responses together with multisensory integration.",
    "path": "terms/29778d127bebfe21422390cb82e99c9c0a2e958e34f4271cda2ad800a59f631d.json"
  },
  {
    "label": "Auditory Illusion Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techAuditoryIllusion",
    "definition": "Stimuli built around auditory illusions — Shepard tones, the missing fundamental, combination tones, binaural spatial illusions — used compositionally.",
    "path": "terms/4d95ca355ec86a9d7bf52747294a20aa614cac10be54d2cc3d96574c05ad1af3.json"
  },
  {
    "label": "Binaural Beat Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techBinauralBeats",
    "definition": "Two sine tones at slightly different frequencies presented dichotically (one per ear), producing a perceived beat at their difference frequency that arises centrally rather than in the air.",
    "path": "terms/fe17a78671c178fea4891339f6c7cc161d9978786dbed20cea45c92078009431.json"
  },
  {
    "label": "Biofeedback",
    "iri": "https://w3id.org/sstim/vocab#techBiofeedback",
    "definition": "A closed-loop practice in which a measured physiological signal (heart rate, heart-rate variability, respiration, muscle tension, or skin conductance) is rendered back to the individual as sensory feedback so that they can learn to self-regulate that function.",
    "path": "terms/dc0798513bd94e1dec6b6b1dc185a5a8821f9c6479695ab4f57c77ed853587c7.json"
  },
  {
    "label": "Broadband / Colored-Noise Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techBroadbandNoise",
    "definition": "White, pink, or brown noise presented as a continuous broadband stimulus; a vehicle for stochastic resonance and for masking.",
    "path": "terms/8cbddeb051030db7e3d95908cb1799cf6e737b8ec38997ef94380a8cad2fec42.json"
  },
  {
    "label": "Click / Pulse Train Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techClickTrain",
    "definition": "Repeated short impulses (clicks, ticks, grains) presented at a target rate to drive steady-state responses.",
    "path": "terms/62e389f851a40288bbbd12d13c85075bae55c0b1afb31a695e6e4d9f4b27821d.json"
  },
  {
    "label": "Closed-Loop Phase-Locked Auditory Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techClosedLoopAuditory",
    "definition": "Sounds delivered at a precise phase of a measured brain or sleep rhythm using EEG or sleep sensors, to reinforce that oscillation.",
    "path": "terms/c83537afabdbe7cba5db9f5f412fadf57d6bb7ef8ed4a5e3ed6891a36c9e6a4a.json"
  },
  {
    "label": "Color / Chromatic Field Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techColorFieldStimulation",
    "definition": "A steady or slowly changing full-field colour — a coloured light wash or whole-screen field, e.g. a Ganzfeld — used as an ambient visual environment rather than as a periodic driver.",
    "path": "terms/42ec10a0dbe982d4fc79cf5da5807c6b74eb1997886e59e7f330bf8b3bcc6d1e.json"
  },
  {
    "label": "Deep Brain Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techDBS",
    "definition": "Electrical stimulation delivered by surgically implanted intracranial electrodes to a deep brain structure with the objective of altering its activity.",
    "path": "terms/d4b1fa47a398f3e5217371bcbccb481e1169ccb376757324e0888cce10accba5.json"
  },
  {
    "label": "Electroconvulsive Therapy",
    "iri": "https://w3id.org/sstim/vocab#techElectroconvulsiveTherapy",
    "definition": "Brief electrical stimulation applied through scalp electrodes to deliberately induce a generalized seizure under anaesthesia, with the objective of altering brain activity.",
    "path": "terms/216b6b622ce229027bd61787fcf72626134628e3576c948c448cf382ef3557d1.json"
  },
  {
    "label": "Focused-Ultrasound Neuromodulation",
    "iri": "https://w3id.org/sstim/vocab#techUltrasoundNeuromod",
    "definition": "Application of spatially focused acoustic energy to an identified neural target with the objective of altering its activity or function.",
    "path": "terms/1703a108487d7c02c869f5f4a22d59a517ec4c71e10f148e2d10243a1135eafd.json"
  },
  {
    "label": "Fractal / Stochastic Rhythmic Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techFractalRhythm",
    "definition": "Rhythms with long-range (1/f) correlated variability rather than rigid periodicity, often used to evoke a more natural sense of timing in movement cueing.",
    "path": "terms/a83a70f76562c3c7e02dfbc804ce0ceb7394d8206a39e66dae8c9b0afefaebf2.json"
  },
  {
    "label": "Frequency-Modulated Tone / Chirp / Glide Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techFrequencyModulation",
    "definition": "A tone whose pitch sweeps over time — vibrato, chirps, adaptive glissandi. Spans both fast modulation (which can evoke frequency-following responses) and slow, breathing-rate modulation (which engages autonomic rather than entrainment pathways).",
    "path": "terms/e92ee1e3e2552eaaf54930ba3cfc35903f31bd80f2d95ee58dc035cccd934ca0.json"
  },
  {
    "label": "Isochronic Tone Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techIsochronicTones",
    "definition": "A single tone switched on and off at evenly spaced intervals (a gated pulse train) at a target rate; a monaural, single-channel entrainment stimulus.",
    "path": "terms/15632f4116828b868fefcc29dfd8c5928150a64047f6e8b686622878b1b0a424.json"
  },
  {
    "label": "Monaural Beat Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techMonauralBeats",
    "definition": "Two close-frequency tones summed in a single channel, producing a physically present amplitude beat at their difference frequency. Distinct from binaural beats, where the beat is a neural construct from dichotic presentation.",
    "path": "terms/87d7f354c6a05c85e28b83d4cc2d6649a079841495b2e2b7366a242a613b0472.json"
  },
  {
    "label": "Music-Structural Entrainment",
    "iri": "https://w3id.org/sstim/vocab#techMusicStructural",
    "definition": "Entrainment to the higher-order structure of music — tempo, meter, groove, harmonic rhythm, and phrase cycles — rather than to a single modulation frequency.",
    "path": "terms/905f1f2b8e7849e084da8235828d97829f2c1266da6277d600ce64cdeb359809.json"
  },
  {
    "label": "Neurofeedback",
    "iri": "https://w3id.org/sstim/vocab#techNeurofeedback",
    "definition": "A closed-loop practice in which a measured brain signal (typically EEG) is rendered back to the individual as sensory feedback so that they can learn to self-regulate that neural activity.",
    "path": "terms/eafb21381a5739d30c642280e94bf3f78c03b6f1d7b0e6d2a912f3a7b6e3e337.json"
  },
  {
    "label": "Notched / Gapped Sound Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techNotchedSound",
    "definition": "Music or noise with a spectral notch removed around a target frequency, or otherwise spectrally tailored for masking and residual inhibition; associated with tinnitus-oriented sound approaches.",
    "path": "terms/14127c7062b38f9f156c9ad0f5e7359d246c6a29cd4574a0bd219d0ea545b7a6.json"
  },
  {
    "label": "Photic / Flicker Visual Driving",
    "iri": "https://w3id.org/sstim/vocab#techPhoticDriving",
    "definition": "Periodic visual flicker — a light source or whole-screen field switched or modulated at a target rate — used to drive occipital rhythms at the flicker frequency. The visual counterpart of isochronic/amplitude-modulated auditory entrainment; at alpha rates it can also evoke stroboscopic imagery (the 'flicker' / Dreamachine phenomenon).",
    "path": "terms/9e1aef061bf28aa6967b865cee44906e0c3c2c060a20d8947b0b324be419aeb3.json"
  },
  {
    "label": "Psychoacoustic Roughness / Beating-Zone Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techRoughness",
    "definition": "Intentional auditory roughness from closely spaced frequencies, deep amplitude modulation, or harmonic interference, used as a textural/affective device.",
    "path": "terms/df75767e7cbf8d25994b9779f116a5040b62c1f69e7c724e95da0ee57e27160a.json"
  },
  {
    "label": "Reference-Pitch Retuning",
    "iri": "https://w3id.org/sstim/vocab#techReferencePitchRetuning",
    "definition": "Music or tones retuned so that a named reference note (commonly A4) is set to a non-standard frequency such as 432 Hz instead of the standard 440 Hz.",
    "path": "terms/c360d68fb9ca9c02b9a7a5fbeab35b76bcb23a678cd998fffb77f3fa981e717f.json"
  },
  {
    "label": "Repetitive Transcranial Magnetic Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techRepetitiveTMS",
    "definition": "Repeated magnetic pulses applied by a coil over the scalp, inducing an electric field in underlying tissue, with the objective of altering cortical activity or excitability.",
    "path": "terms/c4f58d6787fbcc40c210190cd7ae0000b38a233cfba0f7cb48be7970c5b4be28.json"
  },
  {
    "label": "Rhythmic Auditory Cueing",
    "iri": "https://w3id.org/sstim/vocab#techRhythmicAuditoryCueing",
    "definition": "A metronome, drum, footstep, or music-based beat used to entrain movement timing and cadence (rhythmic auditory stimulation, RAS).",
    "path": "terms/3879a743ff9aac9963ae434b20cfd46edee72f2859a54086960dea5e7e446e5d.json"
  },
  {
    "label": "Semantic Subliminal Audio",
    "iri": "https://w3id.org/sstim/vocab#techSubliminalAudio",
    "definition": "Below-threshold or masked spoken messages (affirmations, suggestions) intended to influence behavior or mood without conscious perception.",
    "path": "terms/512d5ebe92ec61c3958dc7f916f365cc1297bcb528671102dd4ea99ee81cffff.json"
  },
  {
    "label": "Solfeggio / Mystical Tuning Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techSolfeggioTuning",
    "definition": "Music or tones tuned to so-called 'Solfeggio frequencies' (e.g. 432 Hz, 528 Hz) or other arbitrary tunings claimed to carry special healing properties. A specific folk-claim case of reference-pitch retuning.",
    "path": "terms/71ebedf7fb0054b6bf117c8333396742bf6fb1a3d3c7aff3bfd71cb8fb459f96.json"
  },
  {
    "label": "Sonification / Auditory Biofeedback",
    "iri": "https://w3id.org/sstim/vocab#techSonification",
    "definition": "Mapping a physiological or behavioral signal (heart rate, HRV, breathing, motion, gait, attention state) into sound, so the listener hears and can regulate that state.",
    "path": "terms/6c11671c2c8687e7523d788356c633d2a73c6f091605eb8188b883a6dc89776d.json"
  },
  {
    "label": "Spatial / Dichotic Auditory Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techSpatialAuditory",
    "definition": "Structured spatial trajectories of sound — HRTF motion, orbiting sources, lateral sweeps, dichotic streams, spatial alternation — rather than simple left/right crossfades.",
    "path": "terms/c73b96f39ce421de190b37fea40e062d059c6f5dc239302926085792b8decf33.json"
  },
  {
    "label": "Targeted Intrathecal Neuromodulatory Agent Delivery",
    "iri": "https://w3id.org/sstim/vocab#techIntrathecalNeuromodulatoryAgentDelivery",
    "definition": "Infusion of a neuromodulatory agent into the intrathecal space, targeted at an identified central nervous system site with the objective of altering its activity or function.",
    "path": "terms/63eb3421928d2eec33cbe438a51daab76e9d09dcca617f6ce42a1e7a7f1f9014.json"
  },
  {
    "label": "Transcranial Alternating Current Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techTACS",
    "definition": "An oscillating electric current applied through scalp electrodes with the objective of altering the amplitude, frequency, or phase of cortical oscillations.",
    "path": "terms/264f31c14b2982607109d2ba3f9d6625c93530effcf21ea58e957421485066d2.json"
  },
  {
    "label": "Transcranial Direct Current Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techTDCS",
    "definition": "A weak constant electric current applied through scalp electrodes with the objective of altering cortical excitability.",
    "path": "terms/0f9e9295ecfb60f269587544849b117c52953a711d9f5e3f33b8ccd681eeabcc.json"
  },
  {
    "label": "Vagus Nerve Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techVagusNerveStimulation",
    "definition": "Electrical stimulation of the vagus nerve, by an implanted device or through the skin at an accessible branch, with the objective of altering autonomic neural regulation.",
    "path": "terms/b0b4386cd30196df51a6455269c71eb55e3039bb2ecc95b866f8f57ec365b76a.json"
  },
  {
    "label": "Vibroacoustic Stimulation",
    "iri": "https://w3id.org/sstim/vocab#techVibroacoustic",
    "definition": "Low-frequency sound delivered through body transducers, chairs, beds, or wearables, so it is felt as well as heard.",
    "path": "terms/9e4db79f892bb7aefc56ba1952d3cd4ef1f7787095a990cf32b43f7deea869fc.json"
  },
  {
    "label": "Vibrotactile Pulse Entrainment",
    "iri": "https://w3id.org/sstim/vocab#techVibrotactileEntrainment",
    "definition": "Rhythmic vibrotactile pulses delivered to the skin (wrist, fingertips, torso, or a wearable) at a target rate to drive somatosensory cortical rhythms. The tactile counterpart of isochronic auditory entrainment; deliverable on consumer hardware via the Web Vibration API.",
    "path": "terms/56b1dec0f91f6fb8899014fdbc336cfcf0919dbc68c1c8b7a6a776f3c4128d1f.json"
  },
  {
    "label": "Voice / Mantra / Chant Guided Audio",
    "iri": "https://w3id.org/sstim/vocab#techVoiceMantra",
    "definition": "Semantic or phonetic vocal stimulation — guided audio, breath counting, mantra or chant repetition — which can also pace breathing.",
    "path": "terms/c9ea8f2021a9f74ffa92da4f42af2e3bc5c703c357da1c1f6252d47d41350846.json"
  }
];
if (typeof module !== 'undefined') module.exports = techniques;
