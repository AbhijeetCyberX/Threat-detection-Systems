use crate::parser::ParsedEvent;
use regex::Regex;
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct TraceStep {
    pub step: String,
    pub detail: String,
    pub matched: bool,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ScanResult {
    pub is_malicious: bool,
    pub red_alert: bool,
    pub severity: String,
    pub threat_category: String,
    pub mitre_tactic: String,
    pub sha256_digest: String,
    pub why_triggered: String,
    pub trace: Vec<TraceStep>,
}

pub fn scan_event(event: &ParsedEvent) -> ScanResult {
    let mut hasher = Sha256::new();
    hasher.update(event.message.as_bytes());
    let digest = format!("{:x}", hasher.finalize());

    let eicar_re = Regex::new(r"(?i)eicar-standard-antivirus-test-file|x5o!p%@ap\[4\\pzx54\(p\)\^7cc\)7\}\$eicar").unwrap();
    let mal_app_re = Regex::new(r"(?i)(malicious_app|rogue_binary|reverse_shell|meterpreter|mimikatz|ransom_encrypt)").unwrap();
    let phish_re = Regex::new(r"(?i)(phishing|credential_harvest|suspicious_email|spoofed_login|wire_transfer_urgent|malicious_attachment)").unwrap();
    let exploit_re = Regex::new(r"(?i)(union\s+select|\.\./\.\./|cmd\.exe\s+/c|powershell\s+-enc|buffer_overflow|rce_attempt)").unwrap();

    let mut trace: Vec<TraceStep> = vec![
        TraceStep {
            step: "1_payload_hashing".into(),
            detail: format!("Computed SHA-256 digest {} over {} bytes", &digest[..12], event.message.len()),
            matched: true,
        },
        TraceStep {
            step: "2_source_context".into(),
            detail: format!("Evaluated source={} device={} ip={}", event.log_source, event.device_id, event.source_ip),
            matched: true,
        },
    ];

    let mut is_malicious = false;
    let mut red_alert = false;
    let mut severity = "LOW".to_string();
    let mut threat_category = "BENIGN_TELEMETRY".to_string();
    let mut mitre_tactic = "None".to_string();
    let mut reasons: Vec<String> = Vec::new();

    if eicar_re.is_match(&event.message) || mal_app_re.is_match(&event.message) {
        is_malicious = true;
        red_alert = true;
        severity = "CRITICAL".to_string();
        threat_category = "MALICIOUS_APP_OR_MALWARE".to_string();
        mitre_tactic = "Execution / Defense Evasion (TA0002 / TA0005)".to_string();
        reasons.push("Malicious application or malware signature matched in Rust scanner".to_string());
        trace.push(TraceStep {
            step: "3_malware_signature_rule".into(),
            detail: "Matched malware/malicious-app pattern -> elevated to CRITICAL + RED ALERT".into(),
            matched: true,
        });
    } else {
        trace.push(TraceStep {
            step: "3_malware_signature_rule".into(),
            detail: "No direct malware/malicious-app signature match".into(),
            matched: false,
        });
    }

    if phish_re.is_match(&event.message) {
        is_malicious = true;
        red_alert = true;
        if severity != "CRITICAL" {
            severity = "HIGH".to_string();
        }
        threat_category = "PHISHING_OR_SUSPICIOUS_EMAIL".to_string();
        mitre_tactic = "Initial Access - Phishing (TA0001 / T1566)".to_string();
        reasons.push("Phishing or suspicious email indicator detected".to_string());
        trace.push(TraceStep {
            step: "4_phishing_email_rule".into(),
            detail: "Matched phishing/suspicious email indicator -> RED ALERT".into(),
            matched: true,
        });
    } else {
        trace.push(TraceStep {
            step: "4_phishing_email_rule".into(),
            detail: "No phishing/suspicious email indicator matched".into(),
            matched: false,
        });
    }

    if exploit_re.is_match(&event.message) {
        is_malicious = true;
        red_alert = true;
        severity = "HIGH".to_string();
        if threat_category == "BENIGN_TELEMETRY" {
            threat_category = "BUG_OR_EXPLOIT_INDICATOR".to_string();
            mitre_tactic = "Exploitation for Client Execution / Initial Access (TA0001 / T1190)".to_string();
        }
        reasons.push("Exploit/bug/injection pattern detected in telemetry".to_string());
        trace.push(TraceStep {
            step: "5_exploit_bug_rule".into(),
            detail: "Matched exploit/bug indicator -> RED ALERT".into(),
            matched: true,
        });
    } else {
        trace.push(TraceStep {
            step: "5_exploit_bug_rule".into(),
            detail: "No exploit/bug pattern matched".into(),
            matched: false,
        });
    }

    let why_triggered = if reasons.is_empty() {
        "No high-risk signatures or anomalies matched; logged as normal telemetry.".to_string()
    } else {
        format!(
            "Triggered because: {}. Execution flow moved from ingestion -> Rust rule evaluation -> Red Alert & triage pipeline.",
            reasons.join("; ")
        )
    };

    ScanResult {
        is_malicious,
        red_alert,
        severity,
        threat_category,
        mitre_tactic,
        sha256_digest: digest,
        why_triggered,
        trace,
    }
}