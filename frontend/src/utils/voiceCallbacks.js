/**
 * Voice Callbacks
 * Handles voice interaction logic and callbacks
 */

/**
 * Create voice message handler
 * Converts voice transcript to message input
 * 
 * @param {Function} setInput - Function to update input state
 * @param {Function} sendMessage - Function to send message
 * @returns {Function} Handler function for voice messages
 */
export const createVoiceMessageHandler = (setInput, sendMessage) => {
  return (transcript) => {
    setInput(transcript);
    sendMessage(transcript);
  };
};

/**
 * Create stream completion handler
 * Handles voice output after message completion
 * 
 * @param {Object} voiceConfig - Voice configuration
 * @param {boolean} voiceConfig.voiceEnabled - Whether voice is enabled
 * @param {Object} voiceConfig.inCallModeRef - Ref to call mode state
 * @param {Function} voiceConfig.speak - TTS speak function
 * @param {Function} voiceConfig.startCallListening - Function to restart listening
 * @returns {Function} Handler for stream completion
 */
export const createStreamCompletionHandler = (voiceConfig) => {
  const { 
    voiceEnabled, 
    inCallModeRef, 
    speak, 
    startCallListening 
  } = voiceConfig;
  
  return (fullText, isMemoryCommand) => {
    // Don't speak memory commands
    if (isMemoryCommand) {
      if (inCallModeRef.current) {
        console.log('📞 Memory command, restarting listening...');
        setTimeout(() => startCallListening(), 500);
      }
      return;
    }
    
    // Speak if voice enabled
    if (voiceEnabled) {
      speak(fullText, () => {
        console.log('🔊 JARVIS finished speaking');
        
        // Restart listening in call mode
        if (inCallModeRef.current) {
          console.log('📞 Restarting listening after JARVIS spoke...');
          setTimeout(() => startCallListening(), 800);
        }
      });
    } else if (inCallModeRef.current) {
      // Voice disabled but in call mode, restart listening
      console.log('📞 Voice disabled, restarting listening...');
      setTimeout(() => startCallListening(), 500);
    }
  };
};

/**
 * Determine if voice should auto-play
 * 
 * @param {boolean} voiceEnabled - Voice enabled state
 * @param {boolean} inCallMode - Call mode state
 * @param {boolean} isMemoryCommand - Whether message is memory command
 * @returns {boolean} Should auto-play voice
 */
export const shouldAutoPlayVoice = (voiceEnabled, inCallMode, isMemoryCommand) => {
  return voiceEnabled && !isMemoryCommand;
};

/**
 * Calculate voice restart delay
 * 
 * @param {boolean} voiceJustPlayed - Whether voice just finished playing
 * @returns {number} Delay in milliseconds
 */
export const getVoiceRestartDelay = (voiceJustPlayed) => {
  return voiceJustPlayed ? 800 : 500;
};