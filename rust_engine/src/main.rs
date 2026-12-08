mod parser;
mod scanner;

use serde::Deserialize;
use serde_json::json;
use std::env;

#[derive(Deserialize)]
struct CliInput {
    log_source: String,
    source_ip: String,
    device_id: String,
    raw_payload: String,
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 2 {
        eprintln!("Usage: sentinel_rust_engine '<json_payload>'");
        std::process::exit(1);
    }

    let parsed_input: CliInput = match serde_json::from_str(&args[1]) {
        Ok(v) => v,
        Err(e) => {
            eprintln!("Invalid JSON input: {}", e);
            std::process::exit(2);
        }
    };

    let parsed_event = parser::parse_log_payload(
        &parsed_input.log_source,
        &parsed_input.source_ip,
        &parsed_input.device_id,
        &parsed_input.raw_payload,
    );

    let scan_result = scanner::scan_event(&parsed_event);

    let output = json!({
        "parsed_event": parsed_event,
        "scan_result": scan_result
    });

    println!("{}", serde_json::to_string_pretty(&output).unwrap());
}