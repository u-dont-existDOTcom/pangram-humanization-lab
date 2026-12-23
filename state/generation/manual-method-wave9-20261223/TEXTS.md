# The texts of this wave, as checked

All written by ChatGPT from notes the coordinator checked. [Results](RESULTS.md).

## `xargs`, repaired: [100% Human](https://www.pangram.com/history/50c893ab-e517-4ce0-91ba-dfb329c38f12)

> xargs reads arguments from standard input and runs a command with them as many times as necessary. If no command is given, xargs runs echo. The arguments written after the command precede those read from the input.
>
> xargs separates arguments at blanks and newlines. Single quotes, double quotes or a backslash keep a blank within an argument; xargs removes the quotes or backslash from the argument. It skips blank lines. If none of -n, -L and -I is given, xargs fills each command line up to the system's size limit and saves the remaining arguments for the next run.
>
> \-n max-args, --max-args=max-args
>
> Use at most max-args input arguments per run. If that many arguments do not fit within the size limit, xargs runs the command with as many as fit. If -x was also given, xargs stops instead.
>
> If more than one of -n, -L and -I is given, xargs ignores all but the last, prints a warning about the ignored options, and continues as if only the last of these options had been given. The exception is that xargs ignores -n 1 after -I.
>
> \-L max-lines
>
> Use at most max-lines nonblank input lines per run. If a line ends in a blank, xargs counts it and the next line as one line. If the next line also ends in a blank, the line after it counts as part of the same line, and so on. If the lines for one run do not fit within the size limit, xargs stops without running the command with those lines, even if -x was not given. If -L is given after -n or -I, xargs ignores the earlier option, prints a warning, and continues using -L unless another of these options is given later.
>
> \-I replace-str
>
> Substitute the input wherever replace-str occurs in the arguments written after the command. xargs now separates the input at newlines only, not at blanks. This option turns on -L 1 and -x, so xargs uses at most one nonblank input line per run and stops if the size limit would be exceeded. It overrides an earlier -n or -L, with a warning. xargs ignores a subsequent -n 1.
>
> \-x, --exit
>
> Stop if the size limit would be exceeded.
>
> \-r, --no-run-if-empty
>
> Do not run the command if the input contains nothing but blanks. Without -r, xargs runs the command once even if the input is empty.
>
> For input consisting of the two lines a b c and d e, xargs -n 2 prints three lines: a b, c d and e. xargs -L 1 prints two lines: a b c and d e. xargs -I '{}' echo '\[{}\]' prints two lines: \[a b c\] and \[d e\].

## Receiving goods, with invented names: [100% Human](https://www.pangram.com/history/31c0e6a8-2cc3-4fa4-8f68-98a48c2b2b87)

> Departmental receiving
>
> Inspect every delivery promptly after it arrives, checking both the contents of the shipment and whether any goods have been damaged. This applies at all Harwick Institute locations, including those off campus and abroad. If you expect to be away for a significant period, arrange for someone else to receive, unpack and inspect your deliveries during your absence.
>
> Recording receipt
>
> For most types of purchase order, goods received in the department must be recorded on a Goods Inward e-form so that the invoice can be paid. The e-form is required when the Order Summary of the purchase order says “Receipt Needed: Yes.” Instructions for completing the e-form are in section 7a of STEP Training.
>
> If Accounts Payable receives an invoice for which the receiving information is missing from Tallybook Finance, it will email the department and will continue to do so until that information has been entered. The department can view the invoice in Tallybook Finance and enter the receiving information there.
>
> Shipping errors
>
> If there has been a shipping error, notify the vendor promptly, giving the purchase order number and enough information for the vendor to correct the error. Also record the error promptly in the Comments and Files tab of the purchase order in Tallybook Finance, giving enough detail to prevent Accounts Payable from making an incorrect payment.
>
> If the shipment contains less or more than was ordered, contact the vendor immediately. Under government regulations, claims must be filed within seven days, and those filed late may be denied.
>
> Damaged goods and returns
>
> Note any damage on the freight bill when you receive the goods. Keep all packing material. As soon as possible, complete an Incident Report for Main Stores or Clinic Stores so that their staff can arrange for a freight inspection and file the claim.
>
> When an item is to be returned, the department is responsible for packing, sealing and labeling it and obtaining a return authorization number. For assistance, call Main Stores at 555-0142.

## `tail`, 906 words: [100% Human](https://www.pangram.com/history/f9d44b7a-5fe7-4baa-9bd5-87c1938fff10)

> tail: Print the last part of files
>
> tail prints the last part of each file named on the command line. If no count is specified, tail prints the last 10 lines of each file. If a file contains fewer lines than the number requested, tail prints the whole file. If no file name is given, or if a file name of - is given, tail reads from standard input.
>
> When more than one file is named, tail prints a header line of the form ==> name \<== before the output from each file, where name is the name of that file. If tail cannot open one of the files, it prints an error message on standard error but still prints the other files, and the exit status is 1.
>
> \-n num, --lines=num
>
> Print the last num lines of each file. But if a + precedes the number, as in -n +num, tail starts printing at line num and continues to the end of the file. Thus tail -n +1 prints the entire file. If both -n and -c are given, tail uses whichever of the two occurs last on the command line.
>
> The number may be followed by a suffix: b multiplies the number by 512, kB by 1000, K by 1024, and M by 1024 times 1024.
>
> \-c num, --bytes=num
>
> Print the last num bytes of each file. Since tail is counting bytes rather than lines, it counts a newline as one byte. With -c +num, tail starts at byte num and prints through to the end of the file. If both -c and -n are given, the last of the two determines what tail prints.
>
> Here, too, a suffix can be appended to num: b multiplies the number by 512, kB by 1000, K by 1024, and M by 1024 times 1024.
>
> For example, suppose numbers.txt contains the numbers 1 to 12, each on a line of its own. Then tail -n 3 numbers.txt prints three lines, containing 10, 11 and 12, respectively, whereas tail -n +11 numbers.txt prints only the two lines containing 11 and 12. The command tail -c 3 numbers.txt prints just the two digits of the number 12 and the newline that follows them.
>
> \-q, --quiet
>
> Omit the header lines. Even if tail is printing from several files, it prints no headers to mark which file the output comes from.
>
> \-v, --verbose
>
> Print header lines. With this option tail prints a header giving the file name even when there is only one file.
>
> \-z, --zero-terminated
>
> Use the NUL byte instead of the newline as the line terminator. With this option tail counts lines on the basis of NUL bytes rather than newlines.
>
> \-f, --follow
>
> Continue printing as data is added to the files. After printing the requested last part of each file, tail keeps running and prints whatever is subsequently added. It continues to do so until stopped (by typing Ctrl-C, for instance). If no file is named and standard input is a pipe, tail ignores the -f option.
>
> When tail follows several files, it prints a header each time it prints from a file other than the one from which it last printed (unless headers are suppressed). If a file being followed becomes shorter, tail reports that the file was truncated and resumes printing from the start of that file.
>
> By default tail follows the file it opened rather than the name under which it opened it, as described below.
>
> \--follow=descriptor
>
> Follow the file that tail opened, rather than its name. This is the form of following that tail uses with -f. If the file is renamed or removed, tail continues to follow the opened file without reporting the change. Thus, if a log file is renamed and another file is started under the original name, tail will still be following the renamed file. The argument descriptor can be given to --follow but not to -f.
>
> \--follow=name
>
> Follow the file by its name rather than continuing to follow the file originally opened. If that file is renamed or removed, tail reports this on standard error, and when another file appears under the given name, tail follows it. However, if none of the files that tail was following is left, tail terminates unless --retry was also specified. The argument name can be given to --follow but not to -f.
>
> \--retry
>
> Keep trying to open a file that does not exist or cannot be read. In the absence of a follow option, tail issues a warning and ignores --retry.
>
> \-F
>
> Follow by name and keep trying to open missing or unreadable files. This option is equivalent to --follow=name --retry. Use -F for a log that is renamed and started again under its original name. When a new file appears under that name, tail prints it from its first line.
>
> \-s num, --sleep-interval=num
>
> Set the interval between successive checks of the file to num seconds when following. The default interval is 1.0 second, and num need not be a whole number of seconds. On Linux the system usually notifies tail of changes to the file, in which case tail does not use this interval to check for such changes.
>
> \--pid=num
>
> When following, stop shortly after process num terminates. The process must be on the same machine as tail. For example,
>
> make > log 2>&1 & tail --pid=$! -f log
>
> Here tail follows the build log and stops when the build is done.

## Key desk, invented facts: [0% Human](https://www.pangram.com/history/532aa716-1356-4a6a-a261-bb19847c77b7)

> Returning meeting-room keys
>
> These instructions apply only to the six numbered meeting-room keys, not staff or master keys. Each returned item consists of one key.
>
> Inspect the key’s numbered tag. If the number is missing or unreadable, put the key in the unnumbered-key envelope, record the return time and ‘number unknown’ on the discrepancy page, and tell the duty manager. Do not hang the key or close any loan entry.
>
> If the number is readable, check the corresponding hook before consulting the key log. If the hook is occupied, put the returned key in the duplicate-key envelope, record the number, return time and ‘duplicate’ on the discrepancy page, and tell the duty manager. Leave the key already on the hook and the loan entry unchanged, even if the log shows the key is out.
>
> Only if the number is readable and the hook is empty should you look up open loan entries for that exact number.
>
> If there is exactly one open entry, record the return time on it and initial it, then hang the key on its hook. This closes the loan.
>
> If there is no open entry, hang the key on its hook, record the number, return time and ‘no open loan’ on the discrepancy page, and tell the duty manager. Do not create or close a loan.
>
> If there is more than one open entry, put the key in the duplicate-record envelope, record the number, return time and ‘multiple open loans’ on the discrepancy page, and tell the duty manager. Leave the hook empty and the loan entries unchanged.
>
> The envelopes hold keys, not records. Whenever instructed to tell the duty manager, do so before your shift ends; if the manager is unavailable, leave a written note in the duty manager’s tray before leaving. Do not resolve duplicate or unknown entries yourself.
>
> Closing count
>
> At closing, one volunteer counts occupied hooks on the physical numbered hook board and notes each missing key number on the closing sheet. On that sheet, record the key count and, separately, the number of open loan entries from the key log. The counts need not agree; do not reconcile them by guessing, as the duty manager handles differences.

## Timetable holder, invented facts: [0% Human](https://www.pangram.com/history/4dd0da31-c8f5-449c-bcb7-375e79cdd774)

> Assembly
>
> Place the wooden base on a flat, cleared tabletop with its shallow channel uppermost. Check that you have the base, two upright clear acrylic panels, two rubber strips and four short removable clips. The panels are identical and interchangeable; no tools are needed. Do not assemble with missing or damaged parts; if anything is missing or visibly cracked, use a complete replacement kit.
>
> Before pairing the panels, slide a rubber strip onto the bottom edge of each. The strips prevent the panel edges rattling against the wood, so do not remove them to ease fitting.
>
> Place the single-sided A5 portrait printout between the panels, with its printed side facing the intended reader and its bottom edge 5 mm above the strips. To hold the sandwich together, fit two clips to each vertical side, one near the top and one near the bottom, all above the strips. Leave the top edge unclipped for page changes.
>
> Lower the joined panels straight into the channel until both strips touch its floor, with no paper between the strips and the base. If the panels will not seat, do not force them. Lift out the assembly, check for a twisted or folded-under strip, straighten it if necessary and try again once. If it still will not seat, stop and use a replacement kit. Nothing is glued or screwed; do not use tape.
>
> Checking the holder
>
> Stand back in front of the holder and check that the printout is legible and upright. Lightly wiggle the top of the assembly; the base should stay flat and the panels should not rattle. If either check fails, lift out the assembly, check placement, strip condition and clip positions against these directions, and refit once. If either check still fails, replace the kit.
>
> Changing the page
>
> Leave the assembly seated and slide the sheet out through the open top, then slide the new same-size printout down, stopping 5 mm above the strips. Leave the clips in place. An empty holder is not a completed setup. All kit parts can be reused; put the old sheet in the paper recycling bin.
