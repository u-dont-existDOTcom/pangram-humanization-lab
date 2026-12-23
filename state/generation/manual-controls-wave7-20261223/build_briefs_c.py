import json,hashlib,sys
B=open('briefs/A2.txt',encoding='utf-8').read(); G=json.load(open('gnu.json')); C1,C2=G['C1'],G['C2']
W={k:t for k,t,h in json.load(open('/home/claude/pangram-humanization-lab/state/generation/manual-controls-wave7-20261223/web-batch-1.json'))}; C3=W['C3']
HOW="""How to write this one. Describe what the program does, with the program as the one acting: what it reads, what it compares, what it prints, what it does when something is missing. Start with the general behaviour, then add what narrows or qualifies it. Where the behaviour could catch a user out, say so there, with the reason. Give each option an entry of its own that can be read alone: the option, then a short order saying what it makes the program do, then its conditions. If a condition holds for two options, say it under both. Don't organise the section by what the reader may want to do.
"""
A3=B.replace(C3,C2).replace("Two corrections an editor made",HOW+"\nTwo corrections an editor made")
US="""Subject: The uniq command: what it does with adjacent repeated lines, its options for output, comparison and delimiter, and one worked example.
Reader: Someone at a shell who has uniq in front of them and needs to know exactly what it will do with their file.

Facts. Use every one, with its conditions and numbers, and add none:
U01. Syntax: uniq [option]... [input [output]]. No input, or input -, means standard input. No output means standard output.
U02. By default the first line of each group of adjacent equal lines is kept. Equal lines with another line between them are not grouped. The input need not be sorted. sort -u removes duplicates anywhere in the input, but sorts the output.
U03. -c, --count: each line of output starts with the number of lines in its run.
U04. Used alone, -d, --repeated prints one line for each repeated run and leaves single lines out; -u, --unique prints only the single lines.
U05. -D, --all-repeated prints every line of the repeated runs and leaves single lines out.
U06. -i, --ignore-case: case doesn't count in the comparison.
U07. -f n, --skip-fields=n skips n fields; a field is optional blanks and then nonblanks. -s n, --skip-chars=n skips n characters. With both, fields are skipped first. A line too short for the skip compares as an empty string.
U08. -w n, --check-chars=n compares at most n characters, after any skips. Without it the whole rest of the line is compared.
U09. Comparison follows the LC_COLLATE locale.
U10. -z, --zero-terminated: lines end in a NUL byte instead of a newline, in input and output.
U11. Example: fruit.txt holds four lines, pear, pear, plum, pear; case-sensitive. Default output pear, plum, pear. -c gives counts 2, 1, 1. -d gives pear once, -D gives pear twice, -u gives plum and then pear.

Limits: These options only; don't call it complete. Mention no option that isn't above.
"""
s,e=B.index("Subject: "),B.index("\nYou decide the order"); U3=(B[:s]+US+B[e:]).replace(C1,C2).replace("Two corrections an editor made",HOW+"\nTwo corrections an editor made")
o={}
for k,v in (('A3',A3),('U3',U3)):
    assert C1 not in U3; open('briefs/%s.txt'%k,'w',encoding='utf-8').write(v); o[k]={'sha256':hashlib.sha256(v.encode()).hexdigest(),'chars':len(v),'words':len(v.split())}
print(json.dumps(o)); json.dump(o,open('/home/claude/pangram-humanization-lab/state/generation/manual-controls-wave7-20261223/briefs-c.json','w'),indent=1)
