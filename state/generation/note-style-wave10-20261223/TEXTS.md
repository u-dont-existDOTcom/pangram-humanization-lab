# The texts of this wave, as checked

All written by ChatGPT from notes the coordinator checked. [Results](RESULTS.md).

## Receiving goods, real facts in packed notes: [100% Human](https://www.pangram.com/history/91ddc756-5b0c-42f8-b180-b82a98a743f0)

> Receiving goods in the department
>
> At all University of Arizona locations, including those off campus and abroad, inspect each delivery promptly upon arrival to check what has been received and whether anything is damaged. If you expect to be away for a significant period, arrange for someone else to receive, unpack and inspect deliveries in your absence.
>
> Recording receipt
>
> Check the Document Overview of the purchase order. If it shows “Receiving Required: Yes”, as it does for most order types, you must record the goods received in the department on a Line Item Receiving e-doc before the invoice can be paid. Instructions for completing this e-doc are given in section 7a of EDGE Learning.
>
> If an invoice has been received but the receiving information is missing from UAccess Financials, Accounts Payable will email the department and will continue to do so until the information is entered. When you receive such an email, view the invoice in UAccess Financials and enter the receiving information.
>
> Problems with deliveries
>
> If there has been a shipping mistake, notify the vendor promptly, giving the purchase order number and enough detail for the vendor to correct the mistake. Also record the mistake promptly in the Notes and Attachments tab of the purchase order in UAccess Financials, giving enough detail to prevent Accounts Payable from making an incorrect payment.
>
> If you receive less or more than was ordered, contact the vendor immediately. Government regulations require that claims be filed within seven days, and a late claim may be denied.
>
> If goods arrive damaged, note the damage on the freight bill at the time of receipt and keep all the packing material. As soon as possible, complete an Exception Report for Central Receiving or AHSC Receiving. The receiving staff will arrange for a freight inspection and file a claim.
>
> Returns
>
> For any item to be returned, the department must pack, seal and label it and obtain a return authorization number.
>
> For assistance, contact Central Receiving at 621-3890.

## Key desk, invented facts in plain notes: [0% Human](https://www.pangram.com/history/5cc64972-d3ca-49f5-93c7-a6226bbd91f0)

> Returning meeting-room keys
>
> These rules cover the six numbered meeting-room keys, not staff or master keys. Deal with one return at a time.
>
> Check the numbered tag first. If its number is missing or unreadable, put the key in the unnumbered-key envelope. Write the return time and ‘number unknown’ on the discrepancy page and tell the duty manager. Do not hang the key or close a loan.
>
> If you can read the number, check its hook on the numbered board before looking at the key log. If there is already a key on the hook, even if the log shows it as out, put the returned key in the duplicate-key envelope. Record the number, time and ‘duplicate’ on the discrepancy page and tell the duty manager. Leave the key on the hook and the loan entry unchanged.
>
> If the hook is empty, look in the log for open loans for that number.
>
> With one open loan, write the return time and your initials on the entry, then hang the key on its hook. This closes the loan.
>
> With no open loan, hang the key on its hook anyway. Record the number, time and ‘no open loan’ on the discrepancy page and tell the duty manager. Do not open or close a loan.
>
> With more than one open loan, put the key in the duplicate-record envelope. Record the number, time and ‘multiple open loans’ on the discrepancy page and tell the duty manager. Leave the hook empty and the entries unchanged.
>
> Write what happened on the discrepancy page, not on the envelopes, which are for keys.
>
> Tell the duty manager before your shift ends. If the manager is absent, put a written note in their tray before leaving. Do not settle duplicates or unknown numbers yourself.
>
> Closing count
>
> At closing, one volunteer counts the keys on the hooks and lists each missing key by number on the closing sheet. Write down the key count and the number of open loans in the log separately. The counts need not agree, and nobody should guess to make them agree. The duty manager deals with any differences.

## Timetable holder, invented facts in plain notes: [0% Human](https://www.pangram.com/history/12a2b25a-02d0-4ecc-8c5f-305a60c06801)

> Assembling the holder
>
> On a cleared, flat table, place the wooden base with its shallow channel facing up. The kit also contains two identical clear acrylic panels that stand upright in the channel, two rubber strips and four short, removable clips. No tools are needed. Check the contents: if any part is missing or visibly cracked, use a complete new kit.
>
> Before bringing the panels together, fit a rubber strip to the bottom edge of each. The strips rest on the base to keep the panels from rattling against the wood. Leave them on even if the panels are difficult to fit.
>
> Place the A5 timetable, printed on one side, upright between the panels with the print facing the readers. Its bottom edge must be 5 mm above the strips, not underneath them. Clip the panels and sheet together before putting them into the base, using two clips on each side, one near the top and one near the bottom, all above the strips. Leave the top edge unclipped for changing the page.
>
> Lower the panels straight into the channel until both strips touch the bottom. If they will not go in, do not force them. Straighten any strip that is twisted or folded under and try once more. If the panels still will not fit, use a new kit. Do not use screws, tape or glue.
>
> Checking the holder
>
> Stand in front of the holder to check that the sheet is upright and readable. Wiggle the top lightly: the base should stay flat and the panels should not rattle. If anything is wrong, remove the panels, check the sheet, strips and clips, then reassemble once. If that does not help, use a new kit.
>
> Changing the timetable
>
> When changing the timetable, leave the panels in the base and the clips in place. Pull the old sheet out through the top and slide in a new one of the same size, stopping with its bottom edge 5 mm above the strips. The holder is not finished without a sheet. All the parts can be reused; put the old sheet in the paper recycling bin.

## `git diff`, repaired: [about 52% Human](https://www.pangram.com/history/6696813b-31cc-428f-8a94-e64692a4a3f6)

> git diff: Examine uncommitted changes
>
> Git has three versions of the files to consider: the working files as they now stand, the snapshot prepared for the next commit (the index), and the version in the last commit (HEAD).
>
> The git status command reports which files are in which state, but not which lines have changed. It also lists new untracked files unless they are ignored. In all three comparisons described here, git diff leaves out untracked files.
>
> With no options, git diff compares the working files with the index and prints the changes that have not yet been staged. If all changes are staged, it prints nothing. If you edit a file again after staging changes to it, the file has both staged and unstaged changes. If you stage an edited line and then edit it again, git diff prints the staged version of the line as removed and the new version as added. git diff --staged prints the change from the version in the last commit to the staged version of that line.
>
> Git begins each file's changes with lines naming the file. Each block of changes begins with a line giving the starting line number and the number of lines covered, unchanged ones included, first before the change and then after it, between @@ marks. Git prefixes added lines with a +, removed lines with a -, and unchanged lines surrounding the changes with a space. It normally prints three unchanged lines on each side of the changes, but prints fewer where the changes are near the start or end of the file.
>
> git diff --staged
>
> Compare the index with the last commit and print the staged changes. If the repository does not yet have a commit, git diff --staged prints everything that is staged.
>
> git diff --cached
>
> Compare the index with the last commit and print the staged changes. This is equivalent to git diff --staged. If there is no commit yet, git diff --cached prints everything that is staged.
>
> git diff HEAD
>
> Compare the working files with the last commit and print the changes without indicating which are staged. If you stage a change and then undo it in the working file, Git prints nothing for that change. If the repository does not yet have a commit, git diff HEAD ends with an error.
>
> \-- path
>
> Limit the comparison to the file named by path. If path names a directory, Git compares all the files within that directory. If neither of the versions being compared has that path, Git prints nothing and gives no error message, just as when the path exists but there are no changes to print. Git accepts -- followed by the path in any of the three comparisons, as in git diff HEAD -- notes.txt.
>
> \--stat
>
> Instead of printing the changed lines, Git prints one line for each changed file, giving the total number of lines added and removed together, so replacing one line counts as two. It also prints a row of + and - signs. When there are too many changes to fit, Git scales down the row, so each sign can represent more than one line. Git accepts this option with any of the three comparisons.
