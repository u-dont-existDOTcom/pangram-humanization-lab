# The four texts of wave 8, as checked

All four are written by ChatGPT from checked facts. Line breaks are as Pangram got them. [Results](RESULTS.md).

## `cut`: [100% Human](https://www.pangram.com/history/9bb4586d-6900-40e6-898e-dbf4101e183d)

> cut: Print selected fields
>
> cut reads its input and prints selected parts of each line to standard output. The parts dealt with here are fields. If no file name is given, or if the file name is -, cut reads from standard input.
>
> cut takes a tab to be the separator between fields unless another delimiter is specified. It prints a line that contains no delimiter in full, unless -s is given.
>
> \-f list, --fields=list
>
> Print the fields specified in list. cut numbers the fields in each line from 1. The list consists of field numbers and ranges separated by commas. A range n-m selects fields n through m; n- selects from field n to the end of the line, and -m selects fields 1 through m.
>
> The list determines which fields cut prints, not their order. It prints the selected fields in the order in which they occur in the input line, and prints each only once, however many times it is specified in the list.
>
> \-d delim, --delimiter=delim
>
> Use delim instead of a tab to separate the input fields. delim must be a single character.
>
> \-s, --only-delimited
>
> Omit lines containing no field delimiter. Without this option, cut prints such lines in full, regardless of the field list.
>
> \--complement
>
> Print the fields not specified in the list. cut prints these fields once each, in input order. Lines containing no delimiter are still printed whole unless -s is given.
>
> \--output-delimiter=string
>
> Put string between the printed fields. Without this option, cut uses the input delimiter. Lines containing no input delimiter are printed unchanged unless -s is given.
>
> For example, consider the two input lines:
>
> aa:bb:cc  
> solo
>
> The command cut -d: -f3,1,1 prints:
>
> aa:cc  
> solo
>
> The command cut -d: -f3,1,1 -s prints only:
>
> aa:cc

## `grep`, context lines: [100% Human](https://www.pangram.com/history/bcb5d0d7-9729-444b-8624-0ff8cbee35c3)

> Context lines in grep
>
> By default, grep prints only the lines that match. Context lines are lines in the input that are near a matching line but do not themselves match.
>
> When printing context, grep does not print any input line twice, however close the matches are. It prints consecutive input lines as one group, so that two or more matching lines may belong to the same group. With a context option, grep prints a line containing just -- between groups that are not consecutive in the input.
>
> \-A num, --after-context=num
>
> Print, in addition to each matching line, num lines of context following it. With -o, grep prints no context lines.
>
> \-B num, --before-context=num
>
> Print, in addition to each matching line, num lines of context preceding it. With -o, grep prints no context lines.
>
> \-C num, --context=num, -num
>
> Print num lines of context before and num lines of context after each matching line. With -o, grep prints no context lines.
>
> \--group-separator=string
>
> Print string instead of -- on the line separating nonconsecutive groups when a context option is given.
>
> \--no-group-separator
>
> Do not print a separator line between nonconsecutive groups when a context option is given.
>
> \-n, --line-number
>
> Start each printed input line with its line number in the input, counting from 1. grep follows the number with a colon for matching lines and a hyphen for context lines.
>
> \-o, --only-matching
>
> Print only the parts of lines that match. Since grep prints only matching parts with this option, it prints no context lines even when a context option is given. It does, however, still print the separator between groups unless its printing has been suppressed.
>
> For example, suppose the input consists of seven lines containing a, hit, b, c, d, hit and e, respectively. The command
>
> grep -n -C1 hit
>
> prints
>
> \1-a  
> 2:hit  
> \3-b  
> \--  
> \5-d  
> 6:hit  
> \7-e
>
> With --no-group-separator, grep omits the line containing -- but prints the remaining lines as before.

## `xargs`: [about 67% Human](https://www.pangram.com/history/021fe382-a44a-4e4b-8a20-e76455bcfa51)

The sentences in bold read AI (Low).

> xargs reads arguments from standard input and runs a command with them as many times as necessary. If no command is given, xargs runs echo. The arguments written after the command precede those read from the input.
>
> **xargs separates arguments at blanks and newlines, but quotes or a backslash keep a blank within an argument. It skips blank lines. With no limiting option, xargs fills each command line up to the system's size limit.**
>
> \-n max-args, --max-args=max-args
>
> Use at most max-args input arguments per run. **xargs may use fewer if it reaches the size limit first, but stops if the limit would be exceeded with -x in effect.**
>
> **Of the options -n, -L and -I, xargs honors only the last one given and issues a warning.** The exception is that xargs ignores -n 1 after -I.
>
> \-L max-lines
>
> Use at most max-lines nonblank input lines per run. **If a line ends in a blank, xargs treats the next line as a continuation of that line. This option turns on -x, so xargs stops if the size limit would be exceeded. It overrides an earlier -n or -I, with a warning.**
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
> For input consisting of the two lines a b c and d e, xargs -n 2 prints three lines: a b, c d and e. xargs -L 1 prints two lines: a b c and d e. xargs -I '{}' echo '[{}]' prints two lines: [a b c] and [d e].

## Receiving goods: [100% Human](https://www.pangram.com/history/6a803074-a4ae-4e2f-a7c3-cb7ce43d7bc9)

From [PPM 5.2](https://policy.arizona.edu/procurement-policy/ppm-52-inspection-items-received-departments), University of Arizona, last revised 1 November 2011.

> Departmental receiving
>
> Inspect every delivery promptly after it arrives, checking both the contents of the shipment and whether any goods have been damaged. This applies at all University of Arizona locations, including those off campus and abroad. If you expect to be away for a significant period, arrange for someone else to receive, unpack and inspect your deliveries during your absence.
>
> Recording receipt
>
> For most types of purchase order, goods received in the department must be recorded on a Line Item Receiving e-doc so that the invoice can be paid. The e-doc is required when the Document Overview of the purchase order says “Receiving Required: Yes.” Instructions for completing the e-doc are in section 7a of EDGE Learning.
>
> If Accounts Payable receives an invoice for which the receiving information is missing from UAccess Financials, it will email the department and will continue to do so until that information has been entered. The department can view the invoice in UAccess Financials and enter the receiving information there.
>
> Shipping errors
>
> If there has been a shipping error, notify the vendor promptly, giving the purchase order number and enough information for the vendor to correct the error. Also record the error promptly in the Notes and Attachments tab of the purchase order in UAccess Financials, giving enough detail to prevent Accounts Payable from making an incorrect payment.
>
> If the shipment contains less or more than was ordered, contact the vendor immediately. Under government regulations, claims must be filed within seven days, and those filed late may be denied.
>
> Damaged goods and returns
>
> Note any damage on the freight bill when you receive the goods. Keep all packing material. As soon as possible, complete an Exception Report for Central Receiving or AHSC Receiving so that their staff can arrange for a freight inspection and file the claim.
>
> When an item is to be returned, the department is responsible for packing, sealing and labeling it and obtaining a return authorization number. For assistance, call Central Receiving at 621-3890.
