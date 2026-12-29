import hashlib
import json
import re
import threading
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass

from app.models import CompressionMode, CompressionProfile, AgentFramework, SessionType


# Caveman vocabulary - simplified words that replace common technical terms
CAVEMAN_VOCABULARY: Dict[str, str] = {
    # Technical terms
    "function": "func",
    "functionality": "func",
    "implementation": "impl",
    "implement": "make",
    "initialize": "init",
    "initialization": "init",
    "configuration": "config",
    "configure": "set",
    "parameter": "param",
    "argument": "arg",
    "variable": "var",
    "constant": "const",
    "definition": "def",
    "declaration": "decl",
    "assignment": "set",
    "expression": "expr",
    "statement": "stmt",
    "condition": "cond",
    "iteration": "loop",
    "recursion": "recur",
    "algorithm": "algo",
    "complexity": "complex",
    "optimization": "opt",
    "performance": "perf",
    "memory": "mem",
    "allocation": "alloc",
    "deallocation": "free",
    "garbage collection": "gc",
    "reference": "ref",
    "pointer": "ptr",
    "array": "arr",
    "dictionary": "dict",
    "collection": "coll",
    "enumeration": "enum",
    "structure": "struct",
    "interface": "iface",
    "implementation": "impl",
    "abstraction": "abstract",
    "encapsulation": "encap",
    "inheritance": "inherit",
    "polymorphism": "poly",
    "composition": "compose",
    "dependency": "dep",
    "injection": "inject",
    "singleton": "single",
    "factory": "make",
    "builder": "build",
    "pattern": "pattern",
    "template": "tmpl",
    "generic": "gen",
    "concurrent": "concurrent",
    "parallel": "parallel",
    "asynchronous": "async",
    "synchronous": "sync",
    "thread": "thread",
    "process": "proc",
    "lock": "lock",
    "mutex": "mutex",
    "semaphore": "sema",
    "channel": "chan",
    "queue": "queue",
    "stack": "stack",
    "heap": "heap",
    "buffer": "buf",
    "stream": "stream",
    "pipeline": "pipe",
    "filter": "filter",
    "transform": "xform",
    "map": "map",
    "reduce": "reduce",
    "aggregate": "agg",
    "accumulate": "acc",
    "iterate": "iter",
    "generate": "gen",
    "yield": "yield",
    "return": "ret",
    "exception": "err",
    "exception handling": "try",
    "throw": "throw",
    "catch": "catch",
    "finally": "finally",
    "logging": "log",
    "debugging": "debug",
    "profiling": "profile",
    "benchmarking": "bench",
    "testing": "test",
    "assertion": "assert",
    "mock": "mock",
    "stub": "stub",
    "fixture": "fixture",
    "coverage": "cover",
    "integration": "int",
    "unit": "unit",
    "end-to-end": "e2e",
    "regression": "regress",
    "deployment": "deploy",
    "release": "release",
    "version": "ver",
    "commit": "commit",
    "branch": "branch",
    "merge": "merge",
    "conflict": "conflict",
    "rebase": "rebase",
    "cherry-pick": "pick",
    "stash": "stash",
    "tag": "tag",
    "repository": "repo",
    "remote": "remote",
    "origin": "origin",
    "upstream": "upstream",
    "downstream": "downstream",
    "pull request": "pr",
    "code review": "review",
    "continuous integration": "ci",
    "continuous deployment": "cd",
    "pipeline": "pipe",
    "stage": "stage",
    "job": "job",
    "step": "step",
    "artifact": "artifact",
    "cache": "cache",
    "environment": "env",
    "variable": "var",
    "secret": "secret",
    "token": "token",
    "credential": "cred",
    "authentication": "auth",
    "authorization": "authz",
    "permission": "perm",
    "role": "role",
    "policy": "policy",
    "rule": "rule",
    "scope": "scope",
    "claim": "claim",
    "audience": "aud",
    "issuer": "iss",
    "subject": "sub",
    "expiration": "exp",
    "issued at": "iat",
    "not before": "nbf",
    "jwt": "jwt",
    "oauth": "oauth",
    "oidc": "oidc",
    "saml": "saml",
    "sso": "sso",
    "identity provider": "idp",
    "service provider": "sp",
    "federation": "fed",
    "trust": "trust",
    "certificate": "cert",
    "key": "key",
    "public key": "pubkey",
    "private key": "privkey",
    "encryption": "enc",
    "decryption": "dec",
    "signature": "sig",
    "hash": "hash",
    "digest": "digest",
    "algorithm": "algo",
    "protocol": "proto",
    "handshake": "shake",
    "session": "sess",
    "cookie": "cookie",
    "header": "header",
    "payload": "payload",
    "body": "body",
    "request": "req",
    "response": "res",
    "status": "status",
    "code": "code",
    "message": "msg",
    "error": "err",
    "warning": "warn",
    "info": "info",
    "debug": "debug",
    "trace": "trace",
    "span": "span",
    "context": "ctx",
    "metadata": "meta",
    "annotation": "annot",
    "label": "label",
    "selector": "sel",
    "match": "match",
    "filter": "filter",
    "sort": "sort",
    "order": "order",
    "limit": "limit",
    "offset": "offset",
    "page": "page",
    "cursor": "cursor",
    "pagination": "paginate",
    "query": "query",
    "mutation": "mutate",
    "subscription": "sub",
    "resolver": "resolve",
    "schema": "schema",
    "type": "type",
    "field": "field",
    "argument": "arg",
    "directive": "dir",
    "fragment": "frag",
    "operation": "op",
    "variable": "var",
    "input": "input",
    "output": "output",
    "interface": "iface",
    "union": "union",
    "enum": "enum",
    "scalar": "scalar",
    "object": "obj",
    "list": "list",
    "non-null": "nonnull",
    "description": "desc",
    "deprecated": "deprec",
    "specified by": "spec",
    "extends": "extends",
    "implements": "impl",
    "directive": "dir",
    "skip": "skip",
    "include": "include",
    "deprecated": "deprec",
    "specified by": "spec",
    # Common verbs
    "create": "make",
    "read": "read",
    "update": "upd",
    "delete": "del",
    "list": "list",
    "get": "get",
    "set": "set",
    "add": "add",
    "remove": "rm",
    "modify": "mod",
    "change": "chg",
    "check": "chk",
    "validate": "valid",
    "verify": "verify",
    "process": "proc",
    "handle": "handle",
    "manage": "mgr",
    "control": "ctrl",
    "monitor": "mon",
    "track": "track",
    "record": "rec",
    "store": "store",
    "load": "load",
    "save": "save",
    "send": "send",
    "receive": "recv",
    "transmit": "tx",
    "connect": "conn",
    "disconnect": "disc",
    "bind": "bind",
    "listen": "listen",
    "accept": "accept",
    "reject": "reject",
    "allow": "allow",
    "deny": "deny",
    "grant": "grant",
    "revoke": "revoke",
    "enable": "enable",
    "disable": "disable",
    "start": "start",
    "stop": "stop",
    "restart": "restart",
    "pause": "pause",
    "resume": "resume",
    "wait": "wait",
    "sleep": "sleep",
    "timeout": "timeout",
    "retry": "retry",
    "abort": "abort",
    "cancel": "cancel",
    "complete": "done",
    "finish": "done",
    "execute": "exec",
    "run": "run",
    "invoke": "call",
    "call": "call",
    "trigger": "trig",
    "emit": "emit",
    "dispatch": "dispatch",
    "broadcast": "bcast",
    "notify": "notify",
    "alert": "alert",
    "warn": "warn",
    "log": "log",
    "report": "report",
    "measure": "measure",
    "calculate": "calc",
    "compute": "comp",
    "evaluate": "eval",
    "analyze": "analyze",
    "inspect": "inspect",
    "observe": "obs",
    "watch": "watch",
    "listen": "listen",
    "subscribe": "sub",
    "unsubscribe": "unsub",
    "publish": "pub",
    "consume": "consume",
    "produce": "produce",
    "transform": "xform",
    "convert": "conv",
    "parse": "parse",
    "serialize": "ser",
    "deserialize": "deser",
    "encode": "enc",
    "decode": "dec",
    "compress": "comp",
    "decompress": "decomp",
    "encrypt": "enc",
    "decrypt": "dec",
    "sign": "sign",
    "verify": "verify",
    "validate": "valid",
    # Common adjectives
    "successful": "ok",
    "failed": "fail",
    "pending": "pend",
    "running": "run",
    "completed": "done",
    "cancelled": "cancel",
    "error": "err",
    "warning": "warn",
    "critical": "crit",
    "fatal": "fatal",
    "important": "imp",
    "required": "req",
    "optional": "opt",
    "mandatory": "mand",
    "forbidden": "no",
    "allowed": "yes",
    "enabled": "on",
    "disabled": "off",
    "active": "on",
    "inactive": "off",
    "online": "on",
    "offline": "off",
    "available": "avail",
    "unavailable": "unavail",
    "ready": "ready",
    "busy": "busy",
    "idle": "idle",
    "blocked": "blocked",
    "waiting": "wait",
    "processing": "proc",
    "queued": "queued",
    "scheduled": "sched",
    "delayed": "delay",
    "expired": "exp",
    "valid": "valid",
    "invalid": "invalid",
    "expired": "exp",
    "fresh": "fresh",
    "stale": "stale",
    "new": "new",
    "old": "old",
    "latest": "latest",
    "previous": "prev",
    "next": "next",
    "first": "first",
    "last": "last",
    "current": "curr",
    "default": "default",
    "custom": "custom",
    "standard": "std",
    "basic": "basic",
    "advanced": "adv",
    "simple": "simple",
    "complex": "complex",
    "easy": "easy",
    "hard": "hard",
    "fast": "fast",
    "slow": "slow",
    "quick": "quick",
    "rapid": "rapid",
    "gradual": "gradual",
    "steady": "steady",
    "stable": "stable",
    "unstable": "unstable",
    "reliable": "reliable",
    "unreliable": "unreliable",
    "secure": "secure",
    "insecure": "insecure",
    "safe": "safe",
    "unsafe": "unsafe",
    "trusted": "trusted",
    "untrusted": "untrusted",
    "verified": "verified",
    "unverified": "unverified",
    "authenticated": "authed",
    "unauthenticated": "unauthed",
    "authorized": "authed",
    "unauthorized": "unauthed",
}

# Reverse mapping for recovery
# Reverse mapping for recovery - preserves first original term per compressed value
# (original dict comprehension kept only the last term per value due to collision issues)
REVERSE_VOCABULARY: Dict[str, str] = {}
for term, caveman in CAVEMAN_VOCABULARY.items():
    REVERSE_VOCABULARY.setdefault(caveman, term)


# Thread-safe recovery store
class RecoveryStore:
    """In-memory store for original texts keyed by recovery reference."""
    
    def __init__(self):
        self._store: Dict[str, str] = {}
        self._lock = threading.Lock()
    
    def put(self, recovery_ref: str, original_text: str) -> None:
        with self._lock:
            self._store[recovery_ref] = original_text
    
    def get(self, recovery_ref: str) -> Optional[str]:
        with self._lock:
            return self._store.get(recovery_ref)
    
    def delete(self, recovery_ref: str) -> bool:
        with self._lock:
            if recovery_ref in self._store:
                del self._store[recovery_ref]
                return True
            return False
    
    def clear(self) -> None:
        with self._lock:
            self._store.clear()


# Global recovery store instance
_recovery_store = RecoveryStore()


def get_recovery_store() -> RecoveryStore:
    """Get the global recovery store instance."""
    return _recovery_store


@dataclass
class CompressionResult:
    original_text: str
    compressed_text: str
    tokens_before: int
    tokens_after: int
    tokens_saved: int
    compression_ratio: float
    recovery_ref: str

    def __repr__(self) -> str:
        """Human-readable summary of compression result."""
        return (
            f"CompressionResult(tokens_before={self.tokens_before}, "
            f"tokens_after={self.tokens_after}, "
            f"tokens_saved={self.tokens_saved}, "
            f"ratio={self.compression_ratio:.2f}, "
            f"ref={self.recovery_ref[:16]}...)"
        )


class CavemanCompressor:
    """Deterministic caveman-style token compressor."""

    def __init__(self, mode: CompressionMode = CompressionMode.COMPRESS, profile: CompressionProfile = CompressionProfile.FULL_SAFE):
        self.mode = mode
        self.profile = profile
        self._profile_config = PROFILE_CONFIGS.get(profile, PROFILE_CONFIGS[CompressionProfile.FULL_SAFE])
        self._min_word_length = self._profile_config["min_word_length"]
        self._preserve_case = self._profile_config["preserve_case"]
        self._preserve_numbers = self._profile_config["preserve_numbers"]
        self._preserve_symbols = self._profile_config["preserve_symbols"]
        self._build_patterns()

    def _build_patterns(self) -> None:
        """Build regex patterns for vocabulary replacement."""
        # Filter by min_word_length from profile config
        min_word_length = self._profile_config["min_word_length"]
        sorted_terms = sorted(
            [term for term in CAVEMAN_VOCABULARY.keys() if len(term) >= min_word_length],
            key=len,
            reverse=True,
        )
        self.patterns = [(re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE), CAVEMAN_VOCABULARY[term]) for term in sorted_terms]

    def _estimate_tokens(self, text: str) -> int:
        """Rough token estimation: ~4 chars per token for English."""
        return max(1, len(text) // 4)

    def compress(self, text: str, session_id: str, request_id: str) -> CompressionResult:
        """Compress text using caveman vocabulary."""
        if self.mode == CompressionMode.PASSTHROUGH:
            tokens = self._estimate_tokens(text)
            return CompressionResult(
                original_text=text,
                compressed_text=text,
                tokens_before=tokens,
                tokens_after=tokens,
                tokens_saved=0,
                compression_ratio=1.0,
                recovery_ref="",
            )

        compressed = text
        for pattern, replacement in self.patterns:
            compressed = pattern.sub(replacement, compressed)

        # Apply profile settings after compression
        if not self._preserve_case:
            compressed = compressed.lower()

        if not self._preserve_numbers:
            pass  # No numbers in current vocabulary

        if not self._preserve_symbols:
            pass  # No symbols handling needed for current vocabulary

        tokens_before = self._estimate_tokens(text)
        tokens_after = self._estimate_tokens(compressed)
        tokens_saved = tokens_before - tokens_after
        compression_ratio = tokens_after / tokens_before if tokens_before > 0 else 1.0

        # Generate recovery reference
        recovery_data = {
            "original_hash": hashlib.sha256(text.encode()).hexdigest()[:16],
            "compressed_hash": hashlib.sha256(compressed.encode()).hexdigest()[:16],
            "session_id": session_id,
            "request_id": request_id,
        }
        recovery_ref = f"ccr://ccr_obj_{hashlib.sha256(json.dumps(recovery_data, sort_keys=True).encode()).hexdigest()[:24]}"

        # Store original text for recovery
        _recovery_store.put(recovery_ref, text)

        return CompressionResult(
            original_text=text,
            compressed_text=compressed,
            tokens_before=tokens_before,
            tokens_after=tokens_after,
            tokens_saved=max(0, tokens_saved),
            compression_ratio=compression_ratio,
            recovery_ref=recovery_ref,
        )

    def recover(self, compressed_text: str, recovery_ref: str) -> str:
        """Attempt to recover original text from compressed using recovery store."""
        # Look up original text from recovery store
        original = _recovery_store.get(recovery_ref)
        if original is not None:
            return original
        # Fallback: try reverse vocabulary (lossy)
        recovered = compressed_text
        for caveman, original_term in REVERSE_VOCABULARY.items():
            recovered = re.sub(rf"\b{re.escape(caveman)}\b", original_term, recovered, flags=re.IGNORECASE)
        return recovered


# Profile configurations
PROFILE_CONFIGS: Dict[CompressionProfile, Dict] = {
    CompressionProfile.FULL_SAFE: {
        "min_word_length": 4,
        "preserve_case": True,
        "preserve_numbers": True,
        "preserve_symbols": True,
    },
    CompressionProfile.BALANCED: {
        "min_word_length": 3,
        "preserve_case": True,
        "preserve_numbers": True,
        "preserve_symbols": False,
    },
    CompressionProfile.AGGRESSIVE: {
        "min_word_length": 2,
        "preserve_case": False,
        "preserve_numbers": False,
        "preserve_symbols": False,
    },
}


def get_compressor(mode: CompressionMode = CompressionMode.COMPRESS, profile: CompressionProfile = CompressionProfile.FULL_SAFE) -> CavemanCompressor:
    """Factory function to get compressor instance."""
    return CavemanCompressor(mode=mode, profile=profile)
