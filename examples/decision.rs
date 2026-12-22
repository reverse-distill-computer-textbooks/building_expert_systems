//! Inspect fixed three-valued evidence and report fired rule IDs.
use std::io::{self, BufRead, Write};
fn assess(case: &[u8]) -> (u8, u8, Vec<u8>) {
    let rules = [
        (1, 1, case[0] == b'Y' && case[1] == b'Y'),
        (1, 2, case[..2].contains(&b'N')),
        (2, 1, case[2] == b'Y'),
        (2, 2, case[3] == b'Y'),
        (2, 2, case[4] == b'Y'),
    ];
    let (mut tier, mut mask, mut trace) = (0, 0, Vec::new());
    for (id, (rank, decision, fires)) in rules.into_iter().enumerate() {
        if !fires { continue; }
        trace.push(id as u8 + 1);
        if rank > tier {
            tier = rank;
            mask = decision;
        } else if rank == tier {
            mask |= decision;
        }
    }
    (tier, mask, trace)
}

fn main() -> io::Result<()> {
    let mut out = io::BufWriter::new(io::stdout().lock());
    for line in io::stdin().lock().lines() {
        let line = line?;
        let case = line.as_bytes();
        if case.len() != 5 || case.iter().any(|c| !b"UNY".contains(c)) {
            eprintln!("expected five evidence symbols from UNY");
            std::process::exit(1);
        }
        let (tier, mask, trace) = assess(case);
        let trace = if trace.is_empty() {
            "-".to_string()
        } else {
            trace.iter().map(u8::to_string).collect::<Vec<_>>().join(",")
        };
        writeln!(out, "{} {} {}", ["REVIEW", "RELEASE", "HOLD", "CONFLICT"][usize::from(mask)], tier, trace)?;
    }
    out.flush()
}
