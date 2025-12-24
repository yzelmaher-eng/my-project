"""
Code Executor Service - ASYNC UPGRADED
Executes Python code safely in isolated subprocess environments
Supports both sync (backwards compatibility) and async execution
"""

import subprocess
import tempfile
import os
import sys
import time
import traceback
import shutil
import asyncio
from typing import Dict, Any
import re
import structlog

logger = structlog.get_logger()


class CodeExecutor:
    def __init__(self, python_executable: str = None):
        """
        Initialize Code Executor
        
        Args:
            python_executable: Path to python interpreter. Defaults to current interpreter.
        """
        self.python_executable = python_executable or sys.executable
        logger.info("code_executor_initialized", python_path=self.python_executable)
    
    # ============================================
    # ASYNC VERSION (NEW - Primary Method)
    # ============================================
    
    async def execute_safe_async(self, code: str, timeout: int = 5) -> Dict[str, Any]:
        """
        Execute code in a separate Python subprocess asynchronously (non-blocking)
        
        Args:
            code: Python code to execute
            timeout: Maximum execution time in seconds
            
        Returns:
            Dict with keys:
                - success (bool): Whether execution succeeded
                - output (str): Standard output
                - logs (str): Detailed execution logs
                - returncode (int): Process return code
                - error (str, optional): Error type if failed
        """
        if not code:
            return {"success": False, "logs": "No code provided to execute.", "output": ""}

        temp_dir = None
        temp_path = None
        
        try:
            # Create a disposable temporary directory
            temp_dir = tempfile.mkdtemp(prefix="jarvis_exec_")
            temp_path = os.path.join(temp_dir, "snippet.py")

            # Write code safely
            with open(temp_path, "w", encoding="utf-8") as f:
                f.write(code)

            cmd = [self.python_executable, temp_path]

            creationflags = 0
            if hasattr(subprocess, "CREATE_NO_WINDOW"):
                creationflags = subprocess.CREATE_NO_WINDOW

            start_ts = time.time()
            
            logger.info(
                "code_execution_started",
                code_length=len(code),
                timeout=timeout,
                temp_file=temp_path
            )
            
            # ASYNC subprocess execution - doesn't block event loop!
            proc = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                creationflags=creationflags
            )
            
            try:
                # Wait with timeout
                stdout_bytes, stderr_bytes = await asyncio.wait_for(
                    proc.communicate(),
                    timeout=timeout
                )
                
                stdout = stdout_bytes.decode('utf-8') if stdout_bytes else ""
                stderr = stderr_bytes.decode('utf-8') if stderr_bytes else ""
                
            except asyncio.TimeoutError:
                # Kill the process if it times out
                try:
                    proc.kill()
                    await proc.wait()
                except:
                    pass
                
                elapsed = time.time() - start_ts
                
                logger.warning(
                    "code_execution_timeout",
                    timeout=timeout,
                    elapsed=elapsed
                )
                
                return {
                    "success": False,
                    "logs": f"⏱️ Execution timed out after {timeout} seconds.",
                    "output": "",
                    "error": "timeout"
                }

            elapsed = time.time() - start_ts
            
            combined = ""
            if stdout:
                combined += f"--- STDOUT ---\n{stdout}\n"
            if stderr:
                combined += f"--- STDERR ---\n{stderr}\n"

            combined = combined.strip() or "<no output>"

            logs = (
                f"✅ Executed with {self.python_executable} in {elapsed:.2f}s\n"
                f"Return code: {proc.returncode}\n\n{combined}"
            )

            success = proc.returncode == 0
            
            logger.info(
                "code_execution_completed",
                success=success,
                elapsed=elapsed,
                return_code=proc.returncode,
                output_length=len(stdout)
            )

            return {
                "success": success,
                "logs": logs,
                "output": stdout,
                "returncode": proc.returncode,
            }

        except Exception as exc:
            tb = traceback.format_exc()
            logger.error(
                "code_execution_error",
                error=str(exc),
                error_type=type(exc).__name__,
                traceback=tb
            )
            logs = f"❌ Exception while trying to run code:\n{tb}"
            return {"success": False, "logs": logs, "output": "", "error": "exception"}

        finally:
            # Cleanup temporary files
            try:
                if temp_dir and os.path.exists(temp_dir):
                    shutil.rmtree(temp_dir)
                    logger.debug("temp_dir_cleaned", path=temp_dir)
            except Exception as e:
                logger.warning("temp_dir_cleanup_failed", error=str(e))
    
    async def self_healing_execution_async(self, prompt: str, max_attempts: int = 3):
        """
        ASYNC version - Extract code from prompt and execute with retries
        
        Supports:
            - Fenced code blocks (```python ... ```)
            - Natural language intents (factorial, fibonacci, etc.)
            - Inline code blocks
            
        Args:
            prompt: User prompt containing code or intent
            max_attempts: Maximum retry attempts
            
        Returns:
            Dict with execution results and logs
        """
        prompt_text = (prompt or "").strip()
        if not prompt_text:
            return {"success": False, "logs": "No prompt provided.", "error": "empty_prompt"}

        code = None

        # Support inline fenced code: ```python print('hi') ```
        one_line = re.search(r"```(?:[a-zA-Z0-9_+\-]+)?\s+(.+?)```", prompt_text, re.DOTALL)
        if one_line:
            code = one_line.group(1).strip()

        # Support multiline fenced code
        if not code:
            fenced_re = re.search(r"```(?:[a-zA-Z0-9_+\-]+\s*)?\n([\s\S]*?)```", prompt_text)
            if fenced_re:
                code = fenced_re.group(1).strip()

        # Try to infer simple intents
        if not code:
            lower = prompt_text.lower()

            # Factorial
            m = re.search(r"factorial (?:of )?(\d+)", lower)
            if m:
                n = int(m.group(1))
                code = (
                    "def factorial(n):\n"
                    "    result = 1\n"
                    "    for i in range(2, n+1):\n"
                    "        result *= i\n"
                    "    return result\n\n"
                    f"print(factorial({n}))"
                )

            # Fibonacci
            if not code:
                m = re.search(r"fibo(?:nacci)? (?:of |for )?(\d+)", lower)
                if m:
                    n = int(m.group(1))
                    code = (
                        "def fib(n):\n"
                        "    a, b = 0, 1\n"
                        "    for _ in range(n):\n"
                        "        a, b = b, a+b\n"
                        "    return a\n\n"
                        f"print(fib({n}))"
                    )

            # Sum range
            if not code:
                m = re.search(r"sum (?:of )?(\d+)(?:\s*(?:to|-|–|\.{2})\s*(\d+))", lower)
                if m:
                    a, b = int(m.group(1)), int(m.group(2))
                    code = f"print(sum(range({a}, {b}+1)))"

            # Prime check
            if not code:
                m = re.search(r"is (\d+) prime", lower)
                if m:
                    n = int(m.group(1))
                    code = (
                        "def is_prime(n):\n"
                        "    if n < 2:\n"
                        "        print(False); return\n"
                        "    if n % 2 == 0 and n != 2:\n"
                        "        print(False); return\n"
                        "    import math\n"
                        "    i = 3\n"
                        "    while i <= math.isqrt(n):\n"
                        "        if n % i == 0:\n"
                        "            print(False); return\n"
                        "        i += 2\n"
                        "    print(True)\n\n"
                        f"is_prime({n})"
                    )

            # Simple calculation
            if not code:
                m = re.search(r"calculate (.+)$", lower)
                if m:
                    expr = m.group(1).strip()
                    if re.fullmatch(r"[0-9+\-*/().\s]+", expr):
                        code = f"print({expr})"

        # Heuristic: recover newlines from single-line code blocks
        if code and "\n" not in code:
            # If semicolons are used, split on them
            if ";" in code:
                parts = [p.strip() for p in code.split(";") if p.strip()]
                if len(parts) > 1:
                    code = "\n".join(parts)
            # If multiple spaces between statements
            elif re.search(r"\s{2,}", code) and re.search(r"\b(def|for|if|while|class|with|try|async)\b", code):
                code = re.sub(r"\s{2,}", "\n", code).strip()

        if not code:
            logger.warning("no_code_detected", prompt_length=len(prompt_text))
            return {
                "success": False,
                "logs": (
                    "❌ No code detected or inferred from the prompt.\n\n"
                    "Provide code inside triple backticks, e.g.:\n"
                    "```python\nprint('hello')\n```\n\n"
                    "Or use natural language:\n"
                    "• 'factorial of 5'\n"
                    "• 'fibonacci for 10'\n"
                    "• 'is 17 prime'\n"
                    "• 'sum of 1 to 100'"
                ),
                "error": "no_code_found",
            }

        logger.info("code_extracted", code_length=len(code), max_attempts=max_attempts)

        # Execute with retries (ASYNC)
        attempts = 0
        logs = []
        
        while attempts < max_attempts:
            attempts += 1
            logs.append(f"\n{'='*50}\n")
            logs.append(f"🔄 Attempt {attempts}/{max_attempts}\n")
            logs.append(f"{'='*50}\n")
            
            try:
                start = time.time()
                result = await self.execute_safe_async(code, timeout=8)
                elapsed = time.time() - start

                success = bool(result.get("success"))
                logs.append(f"⏱️  Execution time: {elapsed:.2f}s\n\n")
                logs.append(result.get("logs", ""))

                if success:
                    logger.info(
                        "self_healing_success",
                        attempts=attempts,
                        elapsed=elapsed
                    )
                    return {
                        "success": True,
                        "logs": "\n".join(logs),
                        "result": result,
                        "attempts": attempts
                    }

                logs.append("\n⚠️  Execution returned success=False. Retrying...\n")
                
                logger.warning(
                    "execution_failed_retrying",
                    attempt=attempts,
                    max_attempts=max_attempts
                )

            except Exception as e:
                tb = traceback.format_exc()
                logs.append(f"\n❌ Exception during execution:\n{tb}\n")
                
                logger.error(
                    "self_healing_exception",
                    attempt=attempts,
                    error=str(e),
                    traceback=tb
                )
                
                if attempts >= max_attempts:
                    return {
                        "success": False,
                        "logs": "\n".join(logs),
                        "error": "exception_during_execution",
                        "traceback": tb,
                        "attempts": attempts
                    }
            
            # Exponential backoff between retries
            if attempts < max_attempts:
                wait_time = 0.5 * (2 ** (attempts - 1))
                logs.append(f"\n⏳ Waiting {wait_time:.1f}s before retry...\n")
                await asyncio.sleep(wait_time)

        logger.error("self_healing_max_attempts_reached", attempts=attempts)
        return {
            "success": False,
            "logs": "\n".join(logs),
            "error": "max_attempts_reached",
            "attempts": attempts
        }
    
    # ============================================
    # SYNC VERSION (Backwards Compatibility)
    # ============================================
    
    def execute_safe(self, code: str, timeout: int = 5) -> Dict[str, Any]:
        """
        SYNCHRONOUS version - Execute code in subprocess (BLOCKING)
        
        ⚠️  This blocks the event loop! Use execute_safe_async() instead.
        Kept for backwards compatibility only.
        
        Args:
            code: Python code to execute
            timeout: Maximum execution time in seconds
            
        Returns:
            Dict with execution results
        """
        if not code:
            return {"success": False, "logs": "No code provided to execute.", "output": ""}

        temp_dir = None
        temp_path = None
        
        try:
            # Create a disposable temporary directory
            temp_dir = tempfile.mkdtemp(prefix="jarvis_exec_")
            temp_path = os.path.join(temp_dir, "snippet.py")

            # Write code safely
            with open(temp_path, "w", encoding="utf-8") as f:
                f.write(code)

            cmd = [self.python_executable, temp_path]

            creationflags = 0
            if hasattr(subprocess, "CREATE_NO_WINDOW"):
                creationflags = subprocess.CREATE_NO_WINDOW

            start_ts = time.time()
            proc = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                encoding="utf-8",
                timeout=timeout,
                check=False,
                creationflags=creationflags,
            )
            elapsed = time.time() - start_ts

            stdout = proc.stdout or ""
            stderr = proc.stderr or ""
            combined = ""

            if stdout:
                combined += f"--- STDOUT ---\n{stdout}\n"
            if stderr:
                combined += f"--- STDERR ---\n{stderr}\n"

            combined = combined.strip() or "<no output>"

            logs = (
                f"Executed with {self.python_executable} in {elapsed:.2f}s\n"
                f"Return code: {proc.returncode}\n\n{combined}"
            )

            success = proc.returncode == 0

            return {
                "success": success,
                "logs": logs,
                "output": stdout,
                "returncode": proc.returncode,
            }

        except subprocess.TimeoutExpired as te:
            tb = traceback.format_exc()
            logs = f"Execution timed out after {timeout} seconds.\n{str(te)}\n{tb}"
            return {"success": False, "logs": logs, "output": "", "error": "timeout"}

        except Exception as exc:
            tb = traceback.format_exc()
            logs = f"Exception while trying to run code:\n{tb}"
            return {"success": False, "logs": logs, "output": "", "error": "exception"}

        finally:
            # Cleanup temporary files
            try:
                if temp_dir and os.path.exists(temp_dir):
                    shutil.rmtree(temp_dir)
            except Exception:
                pass
    
    def self_healing_execution(self, prompt: str, max_attempts: int = 3):
        """
        SYNCHRONOUS version - Extract and execute code with retries (BLOCKING)
        
        ⚠️  This blocks the event loop! Use self_healing_execution_async() instead.
        Kept for backwards compatibility only.
        
        Args:
            prompt: User prompt containing code or intent
            max_attempts: Maximum retry attempts
            
        Returns:
            Dict with execution results
        """
        prompt_text = (prompt or "").strip()
        if not prompt_text:
            return {"success": False, "logs": "No prompt provided.", "error": "empty_prompt"}

        code = None

        # Support inline fenced code
        one_line = re.search(r"```(?:[a-zA-Z0-9_+\-]+)?\s+(.+?)```", prompt_text, re.DOTALL)
        if one_line:
            code = one_line.group(1).strip()

        # Support multiline fenced code
        if not code:
            fenced_re = re.search(r"```(?:[a-zA-Z0-9_+\-]+\s*)?\n([\s\S]*?)```", prompt_text)
            if fenced_re:
                code = fenced_re.group(1).strip()

        # Try to infer simple intents (same logic as async version)
        if not code:
            lower = prompt_text.lower()

            m = re.search(r"factorial (?:of )?(\d+)", lower)
            if m:
                n = int(m.group(1))
                code = (
                    "def factorial(n):\n"
                    "    result = 1\n"
                    "    for i in range(2, n+1):\n"
                    "        result *= i\n"
                    "    return result\n\n"
                    f"print(factorial({n}))"
                )

            if not code:
                m = re.search(r"fibo(?:nacci)? (?:of |for )?(\d+)", lower)
                if m:
                    n = int(m.group(1))
                    code = (
                        "def fib(n):\n"
                        "    a, b = 0, 1\n"
                        "    for _ in range(n):\n"
                        "        a, b = b, a+b\n"
                        "    return a\n\n"
                        f"print(fib({n}))"
                    )

            if not code:
                m = re.search(r"sum (?:of )?(\d+)(?:\s*(?:to|-|–|\.{2})\s*(\d+))", lower)
                if m:
                    a, b = int(m.group(1)), int(m.group(2))
                    code = f"print(sum(range({a}, {b}+1)))"

            if not code:
                m = re.search(r"is (\d+) prime", lower)
                if m:
                    n = int(m.group(1))
                    code = (
                        "def is_prime(n):\n"
                        "    if n < 2:\n"
                        "        print(False); return\n"
                        "    if n % 2 == 0 and n != 2:\n"
                        "        print(False); return\n"
                        "    import math\n"
                        "    i = 3\n"
                        "    while i <= math.isqrt(n):\n"
                        "        if n % i == 0:\n"
                        "            print(False); return\n"
                        "        i += 2\n"
                        "    print(True)\n\n"
                        f"is_prime({n})"
                    )

            if not code:
                m = re.search(r"calculate (.+)$", lower)
                if m:
                    expr = m.group(1).strip()
                    if re.fullmatch(r"[0-9+\-*/().\s]+", expr):
                        code = f"print({expr})"

        # Heuristic: recover newlines from single-line code blocks
        if code and "\n" not in code:
            if ";" in code:
                parts = [p.strip() for p in code.split(";") if p.strip()]
                if len(parts) > 1:
                    code = "\n".join(parts)
            elif re.search(r"\s{2,}", code) and re.search(r"\b(def|for|if|while|class|with|try|async)\b", code):
                code = re.sub(r"\s{2,}", "\n", code).strip()

        if not code:
            return {
                "success": False,
                "logs": (
                    "No code detected or inferred from the prompt.\n\n"
                    "Provide code inside triple backticks, e.g.:\n"
                    "```python\nprint('hello')\n```"
                ),
                "error": "no_code_found",
            }

        # Execute with retries (SYNC)
        attempts = 0
        logs = []
        
        while attempts < max_attempts:
            attempts += 1
            logs.append(f"\n--- Attempt {attempts} ---\n")
            
            try:
                start = time.time()
                result = self.execute_safe(code, timeout=8)
                elapsed = time.time() - start

                success = bool(result.get("success"))
                logs.append(f"Execution time: {elapsed:.2f}s\n")
                logs.append(result.get("logs", ""))

                if success:
                    return {"success": True, "logs": "\n".join(logs), "result": result}

                logs.append("\nExecution returned success=False. Retrying...\n")

            except Exception:
                tb = traceback.format_exc()
                logs.append("Exception during execution:\n")
                logs.append(tb)
                if attempts >= max_attempts:
                    return {
                        "success": False,
                        "logs": "\n".join(logs),
                        "error": "exception_during_execution",
                        "traceback": tb,
                    }

        return {"success": False, "logs": "\n".join(logs), "error": "max_attempts_reached"}