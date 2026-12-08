use serde::{Deserialize, Serialize};
use serde_json::{json, Value};

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ParsedEvent {
    pub source_ip: String,
    pub device_id: String,
    pub log_source: String,
    pub message: String,
    pub normalized_fields: Value,
}

pub fn parse_log_payload(
    log_source: &str,
    source_ip: &str,
    device_id: &str,
    raw_payload: &str,
) -> ParsedEvent {
    let lower = raw_payload.to_lowercase();
    let mut fields = json!({
        "engine": "rust-parser-v1",
        "length_bytes": raw_payload.len(),
        "contains_ip_ref": lower.contains("src=") || lower.contains("from=") || lower.contains("ip="),
    });

    match log_source {
        "firewall" => {
            let action = if lower.contains("deny") || lower.contains("drop") || lower.contains("block") {
                "BLOCKED"
            } else {
                "ALLOWED"
            };
            fields["fw_action"] = json!(action);
        }
        "email" => {
            let has_link = lower.contains("http://") || lower.contains("https://") || lower.contains("bit.ly");
            let urgent = lower.contains("urgent") || lower.contains("verify account") || lower.contains("password reset");
            fields["email_has_link"] = json!(has_link);
            fields["email_urgent_lure"] = json!(urgent);
        }
        "app" => {
            let is_error = lower.contains("error") || lower.contains("exception") || lower.contains("sql") || lower.contains("401") || lower.contains("500");
            fields["app_anomaly_flag"] = json!(is_error);
        }
        _ => {}
    }

    ParsedEvent {
        source_ip: source_ip.to_string(),
        device_id: device_id.to_string(),
        log_source: log_source.to_string(),
        message: raw_payload.to_string(),
        normalized_fields: fields,
    }
}