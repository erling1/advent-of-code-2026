use std::fs;
use std::io;

fn main() {
    let file: Result<Vec<u8>, io::Error> = fs::read("input.txt");
    let numbers: io::BufReader<Result<Vec<u8>, io::Error>>:  = io::BufReader::new(file);
    println!("Hello, world!");
}
