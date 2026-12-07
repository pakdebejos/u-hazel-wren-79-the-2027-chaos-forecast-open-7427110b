"""The 2027 Chaos Forecast Open: one-line entry for make.fun.

The program writes exactly one line - a vivid one-line forecast of how chaotic the 2027 economic crisis will be. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 136 UTF-8 characters, inside the 1-140 gate.
"""
import os

LINE = "In 2027 a dozen eggs costs a day's wage, the corner shop takes IOUs, and the central bank's press release is just the word 'eventually'."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
