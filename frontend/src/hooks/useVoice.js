import { useState, useEffect, useRef } from 'react';
import VoiceManager from '../utils/voiceManager';

export const useVoice = (onVoiceMessage) => {
  const [isListening, setIsListening] = useState(false);
  const [voiceEnabled, setVoiceEnabled] = useState(true);
  const [inCallMode, setInCallMode] = useState(false);
  
  const voiceManager = useRef(null);
  const inCallModeRef = useRef(false);

  // Initialize Voice Manager
  useEffect(() => {
    voiceManager.current = new VoiceManager();
    console.log('🎙️ Voice Manager initialized');
  }, []);

  // 🎤 START SINGLE VOICE INPUT
  const startVoiceInput = () => {
    if (!voiceManager.current) return;

    setIsListening(true);

    const onResult = (transcript) => {
      setIsListening(false);
      
      setTimeout(() => {
        onVoiceMessage(transcript);
      }, 500);
    };

    const onError = (error) => {
      console.error('Voice input error:', error);
      setIsListening(false);
      
      if (error === 'not-allowed') {
        alert('🎤 Microphone access denied. Please allow microphone access in browser settings.');
      } else if (error !== 'no-speech') {
        alert(`🎤 Voice input error: ${error}`);
      }
    };

    voiceManager.current.startListening(onResult, onError, false);
  };

  // 📞 START CALL MODE LISTENING
  const startCallListening = () => {
    if (!voiceManager.current || !inCallModeRef.current) {
      console.log('📞 Not starting - call mode is off');
      return;
    }

    console.log('📞 Starting to listen...');
    setIsListening(true);

    const onMessage = (transcript) => {
      console.log('📞 Call message received:', transcript);
      setIsListening(false);
      onVoiceMessage(transcript);
    };

    const onError = (error) => {
      console.error('📞 Call mode error:', error);
      
      if (error === 'not-allowed') {
        alert('🎤 Microphone access denied. Please allow microphone in your browser settings.');
        voiceManager.current.endCallMode();
        setInCallMode(false);
        inCallModeRef.current = false;
        setIsListening(false);
      } else if (error !== 'no-speech' && error !== 'aborted') {
        console.warn('📞 Call mode error (non-critical):', error);
        if (inCallModeRef.current) {
          console.log('📞 Error occurred, retrying in 1 second...');
          setTimeout(() => startCallListening(), 1000);
        }
      }
    };

    const started = voiceManager.current.startCallMode(onMessage, onError);
    
    if (!started) {
      console.log('📞 Failed to start call mode');
      setInCallMode(false);
      inCallModeRef.current = false;
      setIsListening(false);
    }
  };

  // 📞 TOGGLE CALL MODE
  const toggleCallMode = () => {
    if (!voiceManager.current) return;

    if (inCallMode) {
      console.log('📞 Ending call...');
      voiceManager.current.endCallMode();
      setInCallMode(false);
      inCallModeRef.current = false;
      setIsListening(false);
    } else {
      console.log('📞 Starting call...');
      setInCallMode(true);
      inCallModeRef.current = true;
      startCallListening();
    }
  };

  // 🔇 TOGGLE VOICE OUTPUT
  const toggleVoice = () => {
    setVoiceEnabled(prev => {
      const newState = !prev;
      if (!newState && voiceManager.current) {
        voiceManager.current.stopSpeaking();
      }
      return newState;
    });
  };

  // 🔊 SPEAK TEXT
  const speak = (text, onComplete) => {
    if (voiceEnabled && voiceManager.current) {
      voiceManager.current.speak(text, onComplete);
    } else if (onComplete) {
      onComplete();
    }
  };

  return {
    isListening,
    voiceEnabled,
    inCallMode,
    inCallModeRef,
    voiceManager,
    startVoiceInput,
    startCallListening,
    toggleCallMode,
    toggleVoice,
    speak
  };
};