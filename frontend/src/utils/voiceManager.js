/**
 * Enhanced VoiceManager - Smart STT with Piper TTS Backend
 * Handles Speech Recognition (STT) using Web Speech API
 * Handles Speech Synthesis (TTS) using backend Piper TTS
 */

class VoiceManager {
  constructor() {
    // Speech Recognition (STT)
    this.SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    this.recognition = null;
    this.isInCallMode = false;
    this._currentOnResult = null;
    this._currentOnError = null;
    this._listeningLocked = false;

    // TTS control flags (now for backend TTS)
    this._isTtsPlaying = false;
    this._ttsEndTime = 0;
    this._ttsSilenceBuffer = 2000; // 2 second buffer after TTS ends
    this._currentAudio = null; // Current audio element

    // Backend URL
    this.backendUrl = 'http://localhost:8000';

    // Settings
    this.settings = {
      voice: 'en_US-lessac-medium',
      lang: 'en-US',
      autoSpeak: true
    };
  }

  // =============================
  // TEXT CLEANING (for TTS)
  // =============================
  cleanTextForSpeech(text) {
    let cleaned = text;

    cleaned = cleaned.replace(/```[\s\S]*?```/g, ' code block omitted. ');
    cleaned = cleaned.replace(/`[^`]+`/g, ' ');
    cleaned = cleaned.replace(/^#{1,6}\s+/gm, '');
    cleaned = cleaned.replace(/(\*\*|__)(.*?)\1/g, '$2');
    cleaned = cleaned.replace(/(\*|_)(.*?)\1/g, '$2');
    cleaned = cleaned.replace(/\[([^\]]+)\]\([^\)]+\)/g, '$1');
    cleaned = cleaned.replace(/!\[([^\]]*)\]\([^\)]+\)/g, '');
    cleaned = cleaned.replace(/[\u{1F600}-\u{1F64F}]/gu, '');
    cleaned = cleaned.replace(/[\u{1F300}-\u{1F5FF}]/gu, '');
    cleaned = cleaned.replace(/[\u{1F680}-\u{1F6FF}]/gu, '');
    cleaned = cleaned.replace(/[\u{1F1E0}-\u{1F1FF}]/gu, '');
    cleaned = cleaned.replace(/[\u{2600}-\u{26FF}]/gu, '');
    cleaned = cleaned.replace(/[\u{2700}-\u{27BF}]/gu, '');
    cleaned = cleaned.replace(/[>\|~]/g, ' ');
    cleaned = cleaned.replace(/^[\s]*[-*+]\s+/gm, '');
    cleaned = cleaned.replace(/^[\s]*\d+\.\s+/gm, '');
    cleaned = cleaned.replace(/\s+/g, ' ').trim();

    if (!cleaned || cleaned.length < 3) {
      return 'Response contains only code or special formatting.';
    }

    const maxLength = 1000;
    if (cleaned.length > maxLength) {
      cleaned = cleaned.substring(0, maxLength) + '... Response truncated for voice output.';
    }

    return cleaned;
  }

  // =============================
  // SPEECH SYNTHESIS (Backend Piper TTS)
  // =============================
  async speak(text, onEnd = null) {
    if (!text) return;
    const cleaned = this.cleanTextForSpeech(text);

    // Lock listening during TTS
    this._listeningLocked = true;
    this._isTtsPlaying = true;
    
    // Stop any currently playing audio
    this.stopSpeaking();

    try {
      console.log('🔊 JARVIS speaking (Piper TTS)...');
      
      // Call backend TTS endpoint
      const response = await fetch(`${this.backendUrl}/api/tts`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          text: cleaned,
          voice: this.settings.voice
        })
      });

      if (!response.ok) {
        throw new Error(`TTS request failed: ${response.status}`);
      }

      // Get audio blob
      const audioBlob = await response.blob();
      const audioUrl = URL.createObjectURL(audioBlob);

      // Create audio element and set it up to auto-play
      this._currentAudio = new Audio();
      this._currentAudio.src = audioUrl;
      this._currentAudio.preload = 'auto';
      
      this._currentAudio.onplay = () => {
        console.log('🔊 Piper TTS playing...');
        this._isTtsPlaying = true;
        this._listeningLocked = true;
      };

      this._currentAudio.onended = () => {
        console.log('🔊 Piper TTS finished');
        this._isTtsPlaying = false;
        this._ttsEndTime = Date.now();
        
        // Clean up
        URL.revokeObjectURL(audioUrl);
        this._currentAudio = null;
        
        // Keep listening locked for buffer time
        setTimeout(() => {
          this._listeningLocked = false;
          console.log('🔊 Listening unlocked after TTS silence buffer');
          if (onEnd) onEnd();
        }, this._ttsSilenceBuffer);
      };

      this._currentAudio.onerror = (error) => {
        console.error('🔊 TTS playback error:', error);
        this._isTtsPlaying = false;
        this._ttsEndTime = Date.now();
        
        // Clean up
        URL.revokeObjectURL(audioUrl);
        this._currentAudio = null;
        
        // Unlock listening after error
        setTimeout(() => {
          this._listeningLocked = false;
          console.log('🔊 Listening unlocked after TTS error');
          if (onEnd) onEnd();
        }, this._ttsSilenceBuffer);
      };

      // Play audio - use play() with promise handling for better autoplay support
      try {
        await this._currentAudio.play();
      } catch (playError) {
        console.warn('🔊 Autoplay blocked or failed:', playError);
        // If autoplay fails, user needs to interact first
        throw new Error('Autoplay blocked - user interaction needed');
      }

    } catch (error) {
      console.error('🔊 TTS error:', error);
      this._isTtsPlaying = false;
      this._ttsEndTime = Date.now();
      
      // Unlock listening after error
      setTimeout(() => {
        this._listeningLocked = false;
        if (onEnd) onEnd();
      }, this._ttsSilenceBuffer);
    }
  }

  stopSpeaking() {
    if (this._currentAudio) {
      this._currentAudio.pause();
      this._currentAudio = null;
    }
    this._isTtsPlaying = false;
    this._ttsEndTime = Date.now();
    this._listeningLocked = false;
  }

  isSpeaking() {
    return this._isTtsPlaying;
  }

  // Check if listening is locked (TTS in progress)
  isListeningLocked() {
    return this._listeningLocked;
  }

  // Check if TTS was recently active (within 500ms to prevent self-listening)
  wasRecentlySpeaking(timeWindowMs = 500) {
    return Date.now() - this._ttsEndTime < timeWindowMs;
  }

  // =============================
  // SPEECH RECOGNITION
  // =============================
  startListening(onResult, onError = null, continuous = false) {
    if (!this.SpeechRecognition) {
      if (onError) onError('Speech recognition not supported');
      return false;
    }

    this.recognition = new this.SpeechRecognition();
    this.recognition.lang = this.settings.lang;
    this.recognition.continuous = continuous;
    this.recognition.interimResults = false;
    this.recognition.maxAlternatives = 1;

    this._currentOnResult = onResult;
    this._currentOnError = onError;
    this._isContinuous = continuous;

    this.recognition.onstart = () => console.log('🎤 Listening...');
    
    this.recognition.onresult = event => {
      // CRITICAL: Completely ignore results if listening is locked
      if (this._listeningLocked) {
        console.log('🎤 [BLOCKED] Audio received but listening is locked - ignoring self-audio');
        return;
      }

      // Also check if TTS was recently playing
      if (this.wasRecentlySpeaking(1000)) {
        console.log('🎤 [BLOCKED] TTS recently finished - ignoring echo');
        return;
      }

      const transcript = event.results[event.results.length - 1][0].transcript;
      const confidence = event.results[event.results.length - 1][0].confidence;
      console.log('🎤 Heard:', transcript, `(${Math.round(confidence*100)}%)`);
      if (onResult) onResult(transcript, confidence);
    };
    
    this.recognition.onerror = event => {
      console.error('🎤 Recognition error:', event.error);
      if (onError) onError(event.error);
    };
    
    this.recognition.onend = () => {
      console.log('🎤 Recognition ended');
      
      // Only restart if NOT in a locked state
      if (this.isInCallMode && continuous && !this._isTtsPlaying && !this._listeningLocked) {
        console.log('🎤 Restarting listener...');
        setTimeout(() => this.startListening(this._currentOnResult, this._currentOnError, true), 500);
      } else if (this.isInCallMode && continuous) {
        console.log('🎤 Listener blocked - TTS playing or listening locked');
      }
    };

    try {
      this.recognition.start();
      return true;
    } catch (err) {
      console.error('🎤 Failed to start recognition:', err);
      if (onError) onError(err.message);
      return false;
    }
  }

  stopListening() {
    if (this.recognition) {
      this.recognition.stop();
      this.recognition = null;
    }
  }

  // =============================
  // CALL MODE - Auto Mic & TTS Handling
  // =============================
  startCallMode(onMessage, onError = null, userDebounce = 1000) {
    console.log('📞 Starting call mode...');
    this.isInCallMode = true;
    let userDebounceTimer = null;

    const handleTranscript = (transcript, confidence) => {
      // Ignore if listening is locked
      if (this._listeningLocked) {
        console.log('📞 [BLOCKED] Ignoring transcript - listening locked');
        return;
      }

      transcript = transcript.trim();
      if (!transcript) return;

      clearTimeout(userDebounceTimer);
      userDebounceTimer = setTimeout(() => {
        this.stopListening(); // Stop listening to prevent self-listening
        this._listeningLocked = true; // Lock listening during processing
        console.log('📞 User finished speaking:', transcript);

        if (onMessage) {
          onMessage(transcript, async (lmmResponse) => {
            if (this.settings.autoSpeak && lmmResponse) {
              await this.speak(lmmResponse, () => {
                if (this.isInCallMode) {
                  // Don't restart immediately - let speak() manage the listening lock
                  setTimeout(() => {
                    this._listeningLocked = false;
                    this.startListening(handleTranscript, onError, true);
                  }, 500);
                }
              });
            } else if (this.isInCallMode) {
              this._listeningLocked = false;
              this.startListening(handleTranscript, onError, true);
            }
          });
        }
      }, userDebounce);
    };

    return this.startListening(handleTranscript, onError, true);
  }

  endCallMode() {
    console.log('📞 Ending call mode...');
    this.isInCallMode = false;
    this.stopListening();
    this.stopSpeaking();
  }

  isInCall() {
    return this.isInCallMode;
  }

  // =============================
  // SETTINGS
  // =============================
  updateSettings(newSettings) {
    this.settings = { ...this.settings, ...newSettings };
  }

  getSettings() {
    return { ...this.settings };
  }

  async getVoices() {
    try {
      const response = await fetch(`${this.backendUrl}/api/tts/voices`);
      if (!response.ok) throw new Error('Failed to fetch voices');
      const data = await response.json();
      return data.voices;
    } catch (error) {
      console.error('Failed to load voices:', error);
      return [];
    }
  }

  setVoice(voiceName) {
    this.settings.voice = voiceName;
    console.log('🎙️ Voice changed to:', voiceName);
  }
}

export default VoiceManager;