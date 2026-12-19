# wb

Initially envisioned as a whiteboard to jot down ideas and to dos while using the terminal with just a command. Categorized by subject and modifiable or accessible from the terminal. Why can't it be more though?

## Long Term scope (includes future features not necessarily included in each iteration)

### CLI commands

- Add
- Remove
- Modify
- Mark complete
- View category list
- View item
- View item history
- View item list
- Export item
- Export list

### Item Data Model

Resides in a sql table

Note: required means field shall exist and be filled,

- unique ID (required, unique) (int) (system provided)

- Title (required) (string) (user provided)

- Text description (not required) (string) (user provided) (omission produces a NULL value)

- Category (required , defaults to uncategorized) (string) (user provided when supplied, uncategorized when omitted)

- Creation date (required) (date) (system provided)

- Completion status (required) (boolean default false) (system provided)

- Archive status (required) (boolean default false) (system provided)

- Completion date (empty upon creation, filled upon completion) (date) (system provided)

- Archived date (empty upon creation, filled upon archival) (date) (system provided)

- Modification history (required, blame style) (list of events with and ordered by date and time) (system provided with first item creation) (stored in separate table)

### Internals

- Missing or invalid data returns an error indicating what field is incomplete or invalid and return to the field for completion (future behavior)
- Items to be stored in a database using sqlite3 with every item field represented not necessarily filled
-- History tracking system to include modifications to the text description or title as well as category reassignment, completion, and archiving
- Whiteboard tracking system
- Removal doesn't delete it archives
- Database setup in a dedicated module
- Testing using unittest
- Installed executable

#### Item Created  

    => User input data one field at time
        => Data model validated
    => Database entry creation transaction
        => Save item
        => Record creation in history
    => Commit

#### Item Modified

    => Find item
    => User modifies data one field at a time
        => Modified data validated
    => Database entry modification transaction
        => Update item state
        => History appended
    => Commit

#### Validation

### GUI format

- To resemble post-its
- To be dynamic web implementation
- Each item can be moved around a whiteboard
- Whiteboards can be created and items added to create idea boards
- List views
- Modification capabilities

## First implementation

- To include add, remove, modify, list, complete, and history
- Needs a database and ability to write to and modify the data as well as persist.
- Needs validation checks to ensure the required data is present in each new entry, this version will end in an error requiring rerunning of the command
- Testing to assess error handling robustness
- History records completion and archiving
- Needs a way to view active, archived, and a combined list.
- Must have all item data fields

Command structure

wb add --title ... --description ... --category ...
wb modify --id ... --title ... --description ... --category ...
wb remove --id ...
wb complete --id ...
wb list --status active|archived|all
wb history --id ...
