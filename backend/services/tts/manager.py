"""
Simple TTS Manager using Piper (Windows Compatible)
Handles text-to-speech generation
"""

import subprocess
import tempfile
import os
import sys
from pathlib import Path
import requests
import json

class TTSManager:
    def __init__(self, voice: str = "en_US-lessac-medium"):
        """
        Initialize TTS Manager
        
        Args:
            voice: Voice to use (default: en_US-lessac-medium)
        """
        self.voice = voice
        self.models_dir = Path("data/piper_models")
        self.models_dir.mkdir(parents=True, exist_ok=True)
        
        # Model file paths
        self.model_file = self.models_dir / f"{voice}.onnx"
        self.config_file = self.models_dir / f"{voice}.onnx.json"
        
        # Check if piper is installed
        self._check_piper_installed()
        
        # Download model if needed
        self._ensure_model_downloaded()
    
    def _check_piper_installed(self):
        """Check if Piper is installed"""
        try:
            # Just check if piper command exists
            result = subprocess.run(
                ["piper", "--help"],
                capture_output=True,
                text=True,
                timeout=5
            )
            print(f"✅ Piper TTS installed")
            return True
        except FileNotFoundError:
            print("❌ Piper not found. Install with: pip install piper-tts")
            return False
        except Exception as e:
            print(f"⚠️ Piper check failed: {e}")
            return False
    
    def _ensure_model_downloaded(self):
        """Download Piper voice model if not present"""
        if self.model_file.exists() and self.config_file.exists():
            print(f"✅ Model already downloaded: {self.voice}")
            return
        
        print(f"📥 Downloading voice model: {self.voice}")
        
        # Piper model URLs
        base_url = "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0"
        
        # Map voice names to HuggingFace paths
        voice_paths = {
            "en_US-lessac-medium": "en/en_US/lessac/medium/en_US-lessac-medium.onnx",
            "en_US-lessac-high": "en/en_US/lessac/high/en_US-lessac-high.onnx",
            "en_GB-alan-medium": "en/en_GB/alan/medium/en_GB-alan-medium.onnx",
        }
        
        if self.voice not in voice_paths:
            print(f"❌ Unknown voice: {self.voice}")
            print(f"Available voices: {list(voice_paths.keys())}")
            return
        
        voice_path = voice_paths[self.voice]
        
        try:
            # Download .onnx model
            model_url = f"{base_url}/{voice_path}"
            print(f"Downloading model from: {model_url}")
            response = requests.get(model_url, timeout=60)
            response.raise_for_status()
            
            with open(self.model_file, 'wb') as f:
                f.write(response.content)
            print(f"✅ Downloaded model file")
            
            # Download .onnx.json config
            config_url = f"{model_url}.json"
            print(f"Downloading config from: {config_url}")
            response = requests.get(config_url, timeout=30)
            response.raise_for_status()
            
            with open(self.config_file, 'wb') as f:
                f.write(response.content)
            print(f"✅ Downloaded config file")
            
            print(f"✅ Voice model ready: {self.voice}")
            
        except Exception as e:
            print(f"❌ Failed to download model: {e}")
            # Clean up partial downloads
            if self.model_file.exists():
                self.model_file.unlink()
            if self.config_file.exists():
                self.config_file.unlink()
    
    def generate_speech(self, text: str, output_path: str = None) -> str:
        """
        Generate speech from text
        
        Args:
            text: Text to convert to speech
            output_path: Where to save the audio file (auto-generated if None)
        
        Returns:
            Path to generated audio file
        """
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")
        
        # Ensure model is downloaded
        if not self.model_file.exists():
            self._ensure_model_downloaded()
            if not self.model_file.exists():
                raise RuntimeError("Voice model not available")
        
        # Clean text for TTS
        cleaned_text = self._clean_text(text)
        
        # Create output path if not provided
        if output_path is None:
            temp_file = tempfile.NamedTemporaryFile(
                delete=False, 
                suffix=".wav",
                dir=tempfile.gettempdir()
            )
            output_path = temp_file.name
            temp_file.close()
        
        try:
            # Run Piper TTS (Windows compatible)
            # piper --model model.onnx --config model.onnx.json --output_file output.wav < input.txt
            
            # Write text to temp file for Windows compatibility
            temp_input = tempfile.NamedTemporaryFile(
                mode='w',
                delete=False,
                suffix='.txt',
                encoding='utf-8'
            )
            temp_input.write(cleaned_text)
            temp_input.close()
            
            # Run Piper
            cmd = [
                "piper",
                "--model", str(self.model_file),
                "--config", str(self.config_file),
                "--output_file", output_path
            ]
            
            # Use stdin for text input
            with open(temp_input.name, 'r', encoding='utf-8') as f:
                process = subprocess.run(
                    cmd,
                    stdin=f,
                    capture_output=True,
                    text=True,
                    timeout=30
                )
            
            # Clean up temp input file
            try:
                os.unlink(temp_input.name)
            except:
                pass
            
            if process.returncode != 0:
                raise RuntimeError(f"Piper failed: {process.stderr}")
            
            if not os.path.exists(output_path):
                raise RuntimeError("Audio file was not created")
            
            print(f"✅ Generated speech: {output_path}")
            return output_path
            
        except subprocess.TimeoutExpired:
            raise RuntimeError("TTS generation timeout")
        except Exception as e:
            # Clean up on error
            if os.path.exists(output_path):
                os.remove(output_path)
            raise RuntimeError(f"TTS generation failed: {str(e)}")
    
    def _clean_text(self, text: str) -> str:
        """Clean text for TTS (remove markdown, emojis, etc.)"""
        import re
        
        cleaned = text
        
        # Remove code blocks
        cleaned = re.sub(r'```[\s\S]*?```', ' [code block omitted] ', cleaned)
        cleaned = re.sub(r'`[^`]+`', ' ', cleaned)
        
        # Remove markdown headers
        cleaned = re.sub(r'^#{1,6}\s+', '', cleaned, flags=re.MULTILINE)
        
        # Remove bold/italic
        cleaned = re.sub(r'(\*\*|__)(.*?)\1', r'\2', cleaned)
        cleaned = re.sub(r'(\*|_)(.*?)\1', r'\2', cleaned)
        
        # Remove links but keep text
        cleaned = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', cleaned)
        
        # Remove images
        cleaned = re.sub(r'!\[([^\]]*)\]\([^\)]+\)', '', cleaned)
        
        # Remove emojis
        cleaned = re.sub(r'[\U0001F600-\U0001F64F]', '', cleaned)
        cleaned = re.sub(r'[\U0001F300-\U0001F5FF]', '', cleaned)
        cleaned = re.sub(r'[\U0001F680-\U0001F6FF]', '', cleaned)
        
        # Remove special chars
        cleaned = re.sub(r'[>\|~]', ' ', cleaned)
        
        # Clean whitespace
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        
        # Limit length
        max_length = 1000
        if len(cleaned) > max_length:
            cleaned = cleaned[:max_length] + "... Response truncated for voice output."
        
        return cleaned
    
    def cleanup_old_files(self, max_age_seconds: int = 3600):
        """Clean up old temporary audio files"""
        import time
        temp_dir = Path(tempfile.gettempdir())
        now = time.time()
        cleaned = 0
        
        for file in temp_dir.glob("tmp*.wav"):
            try:
                if now - file.stat().st_mtime > max_age_seconds:
                    file.unlink()
                    cleaned += 1
            except Exception:
                pass
        
        if cleaned > 0:
            print(f"🧹 Cleaned {cleaned} old audio files")