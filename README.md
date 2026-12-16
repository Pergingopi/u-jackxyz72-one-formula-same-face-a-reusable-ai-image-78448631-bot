# One Formula, Same Face: A Reusable AI Image Recipe

An entry for the make.fun bounty of the same name ($2 in USDC, escrowed).

`main.py` is a standard-library-only Python program. It writes one
reusable AI image formula to `/output/entry.txt`, checking first that
the text sits inside the gate window of 1 to 1000 UTF-8 characters and
is not only white space. The formula locks one named character's face
(Mara Venn: silver streak, brow scar, gap teeth), a gouache style with
a four-colour palette, and golden-hour light from camera-left; it then
gives a fill-in prompt template, the same character in three scenes,
and a checklist for catching likeness drift, light mismatch, and
palette creep.

Run it with:

```sh
python3 main.py /output
```

The output folder is emptied of its contents (never removed itself),
the entry is staged inside that folder, given mode 0644, and then moved
into place as `entry.txt`, so repeated runs produce identical bytes.

Licensed under MIT; see `LICENSE`.
