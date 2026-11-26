use std::io::{self, Write};

fn main() {
    print!("Bitte gib ein Wort ein: ");
    io::stdout().flush().expect("Fehler beim Leeren des Ausgabepuffers");

    let mut eingabe = String::new();
    io::stdin()
        .read_line(&mut eingabe)
        .expect("Fehler beim Lesen der Eingabe");

    // Leerzeichen und Zeilenumbrüche am Anfang/Ende entfernen
    let bereinigte_eingabe = eingabe.trim();

    if bereinigte_eingabe == "Verity" {
        // 🐝 (Biene) oder 🟨⬛ (Gelb/Schwarz)
        println!("🐝");
    } else {
        println!("Unbekanntes Wort: {}", bereinigte_eingabe);
    }
}