1. Scan letters left to right, retaining a reduced stack. If the next letter is inverse to the last one, pop; otherwise append. The stack is obtained by deletions.

2. Reading a letter and its inverse restores any already reduced stack. Thus inserting or deleting such a pair anywhere cannot change the final stack. Any reduced outcome equals its own stack, so all reduced outcomes coincide.
