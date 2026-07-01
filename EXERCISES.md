# Chapter 2 Practice

These exercises are based on the code after the first two chapters of
Build Your Own Text Editor. They are meant to practice code changes, state,
rendering, input handling, and boundary cases rather than memorizing terminal
flags.

## Suggested Order

1. Add a status bar.
2. Add a centered welcome message.
3. Add simple cursor movement.
4. Parse arrow keys.
5. Refresh window size manually.
6. Refactor rendering functions.

## 1. Add A Status Bar

Show this on the last row of the screen:

```text
-- KILO -- 80x24
```

Use the real values from `E.screencols` and `E.screenrows`.

Requirements:

- Draw `~` rows only up to the row before the last row.
- The status bar must not be wider than the terminal.
- If the terminal is narrow, truncate the status bar instead of wrapping.
- Continue using `abAppend`; do not print directly with `printf`.

Practice focus:

- Boundary control
- String formatting
- Separating rendering responsibilities

## 2. Add Simple Cursor Movement

Add cursor state to `struct editorConfig`:

```c
int cx;
int cy;
```

Support these movement keys:

```text
h left
j down
k up
l right
```

Requirements:

- The cursor must not move outside the screen.
- After each refresh, move the terminal cursor to `E.cx` and `E.cy`.
- Remember that terminal cursor positions start at `1`, while editor state can
  start at `0`.

Hint:

```c
"\x1b[%d;%dH"
```

Practice focus:

- State-driven UI
- Coordinate conversion
- Boundary checks

## 3. Refactor Clear-Screen Logic

The clear-screen escape sequence appears in more than one place:

```c
write(STDOUT_FILENO, "\x1b[2J", 4);
write(STDOUT_FILENO, "\x1b[H", 3);
```

Create:

```c
void editorClearScreen(void);
```

Requirements:

- Use it in `die()`.
- Use it when quitting with `Ctrl-Q`.
- Think carefully before using it inside `editorRefreshScreen()`, because that
  function uses the append buffer for batched output.

Practice focus:

- Removing duplication
- Choosing useful abstractions
- Preserving output behavior

## 4. Add `abAppendChar`

Add:

```c
void abAppendChar(struct abuf *ab, char c);
```

Requirements:

- Use it in places where appending one character is clearer.
- It may call `abAppend()` internally.
- Think about the cost of reallocating for every single character, but do not
  optimize yet.

Practice focus:

- Small API design
- Encapsulation
- Performance awareness

## 5. Add A Centered Welcome Message

Display this around one third of the way down the screen:

```text
Kilo editor -- version 0.0.1
```

Requirements:

- The line should still begin with `~`.
- Center the welcome message horizontally.
- If the terminal is too narrow, truncate the message.
- Do not hard-code the terminal width.

Practice focus:

- String length
- Centering calculation
- Responsive terminal rendering

## 6. Return `int` From `editorReadKey`

Change:

```c
char editorReadKey(void);
```

to:

```c
int editorReadKey(void);
```

Requirements:

- Normal character input should still work.
- Read errors should still call `die("read")`.
- Update callers so the types stay consistent.
- Be able to explain why `int` is a better return type for representing keys.

Practice focus:

- Evolving an interface
- Choosing useful types
- Preparing for special keys

## 7. Parse Arrow Keys

Recognize escape sequences for arrow keys:

```text
ESC [ A
ESC [ B
ESC [ C
ESC [ D
```

Define:

```c
enum editorKey {
    ARROW_LEFT = 1000,
    ARROW_RIGHT,
    ARROW_UP,
    ARROW_DOWN
};
```

Requirements:

- Arrow keys should move the cursor.
- Pressing `ESC` alone should not hang the editor.
- If parsing fails, returning `'\x1b'` is acceptable.

Practice focus:

- Small state machines
- Input stream parsing
- Timeout-aware reads

## 8. Refresh Window Size Manually

Add a `Ctrl-L` command that calls:

```c
getWindowSize(&E.screenrows, &E.screencols);
```

Requirements:

- After resizing, keep the cursor inside the valid screen area.
- Avoid states where `E.cx >= E.screencols` or `E.cy >= E.screenrows`.

Practice focus:

- Keeping global state consistent
- Handling resize-like events
- Defensive boundary updates

## 9. Split Rendering Functions

Refactor rendering into functions like:

```c
void editorDrawRows(struct abuf *ab);
void editorDrawStatusBar(struct abuf *ab);
void editorMoveCursor(struct abuf *ab);
```

Requirements:

- `editorRefreshScreen()` should mostly organize the rendering flow.
- Each helper function should have one clear responsibility.
- Behavior should stay the same after the refactor.

Practice focus:

- Function responsibility
- Readable structure
- Behavior-preserving refactoring

## 10. Test `abAppend`

Write a temporary test function:

```c
void testAbuf(void);
```

Test these cases:

- Initial `ab.len == 0`
- After appending `"abc"`, length is `3`
- After appending `"de"`, content is `"abcde"`
- `abFree()` does not crash

You can call it at the start of `main()` while testing, then remove or comment
it out afterward.

Practice focus:

- Testing small modules
- String and memory handling
- Verifying behavior instead of only reading code

