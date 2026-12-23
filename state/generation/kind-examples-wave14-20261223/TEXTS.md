# The texts of this wave, as checked

All written by ChatGPT from notes the coordinator checked. [Results](RESULTS.md). Sentences in bold are the ones that read AI.

## `git diff` on an example, opening repaired: [100% Human](https://www.pangram.com/history/868ec1ca-58eb-475d-be4e-4788bc6bd4af)

> To follow along, set up a repository with the following two files, commit both, and start with nothing changed or staged.
>
> The three lines of walk.txt are:
>
> Bring water.  
> Meet at 9.  
> Park behind the hall.
>
> The two lines of names.txt (which you won't use until the second round of changes) are:
>
> Anna  
> Tomas
>
> In walk.txt, change 9 to 10, save the file and run git diff. Below a few lines identifying the file and a line between @@ marks (explained further down), you should see these four lines, with a space in front of the first and last:
>
>  Bring water.  
> \-Meet at 9.  
> \+Meet at 10.  
>  Park behind the hall.
>
> The minus sign marks the line as it was in the last commit, and the plus sign marks the line as it is now. Since nothing has been staged yet, git diff compares the file with the last commit here.
>
> The lines with a space in front have not changed. git diff shows up to three unchanged lines on each side of a change and leaves out the rest of the file.
>
> Run git add walk.txt. If you run git diff now, it prints nothing. To see the change from 9 to 10, which is now staged, run git diff --staged. The option --cached is another name for --staged.
>
> Next, change 10 to 10:30 in walk.txt and add Priya at the end of names.txt. Leave both changes unstaged and run git diff. For names.txt you get +Priya, and for walk.txt you get -Meet at 10. and +Meet at 10:30. Note that the line with the minus sign is now the one you staged rather than the one you last committed. Running git diff --staged still shows the change from 9 to 10.
>
> To compare the files with the last commit, run git diff HEAD. Along with +Priya, you now get -Meet at 9. and +Meet at 10:30. The line with 10 that you staged does not appear in this diff.
>
> Above the changes for each file, git diff prints a few lines identifying the file, the first beginning with diff --git. These are followed by a line between @@ marks. For names.txt this line reads @@ -1,2 +1,3 @@, meaning that the part shown was two lines long, starting at line 1, before the change and is three lines long, starting at line 1, after it.
>
> For a summary of the changes since the last commit, run git diff HEAD --stat:
>
> names.txt \| 1 +  
> walk.txt \| 2 +-  
> 2 files changed, 2 insertions(+), 1 deletion(-)
>
> The change to a single line in walk.txt counts as two here, since one line has been taken out and another put in.
>
> To see only the change in names.txt, run git diff -- names.txt. You can use the same ending after git diff HEAD, or after git diff --staged, which prints nothing for names.txt here because Priya is not staged.
>
> Create a new file, bus.txt. Until you add it with git add, it will not appear in git diff, git diff --staged or git diff HEAD. You can see it listed as ?? bus.txt by running git status --short. After you run git add bus.txt, it appears in the output of git diff --staged.

## Rule explained: the FTC's Cooling-Off Rule: [100% Human](https://www.pangram.com/history/71d1f80d-f45d-47cd-a2e7-d46882c63ffe)

> The Federal Trade Commission’s Cooling-Off Rule gives you three days to cancel some sales made at your home (even if you invited the salesperson), workplace or dormitory, or at a place the seller is using temporarily, such as a hotel or motel room, a convention center, a fairground or a restaurant.
>
> The rule excludes sales under $25 at home or under $130 at a temporary place, sales made entirely online, by mail or by phone, sales made after discussions at the seller’s permanent place of business, and things needed for an emergency.
>
> Also excluded are real estate, insurance and securities; cars, vans and trucks sold at temporary locations by sellers with permanent places of business; and arts and crafts sold at fairs, malls or schools. If you asked the seller to come and make a repair, the repair isn’t covered, but anything you buy beyond the repair is.
>
> At the sale, the seller must tell you that you can cancel and give you two copies of a cancellation form and a dated contract or receipt bearing the seller’s name and address. These documents must be in the language used for the sale.
>
> You have until midnight of the third business day after the sale to cancel. Saturdays count, but Sundays and federal holidays don’t. For a Monday sale, the deadline is midnight Thursday; for a Friday sale, midnight Tuesday, or midnight Wednesday if the following Monday is a federal holiday.
>
> You don’t have to give a reason. Sign and date one copy of the form and mail it to the address given for cancellations. If you have no form, send a letter instead. Either must be postmarked before midnight of the third business day. Send it by certified mail and you get a return receipt, which proves when it was mailed and when it was delivered. Keep a copy for yourself.
>
> Once you cancel, the seller has 10 days to refund all your money, cancel and return any check, give back anything you traded in and tell you whether the goods you still have will be picked up or left with you.
>
> Within 20 days the seller must pick up any goods to be returned or pay for postage if you agreed to mail them back. You must have the goods ready in as good a condition as when you received them. If you don’t, or if you agree to mail them back and fail to do so, you still owe what the contract says.
>
> This is the federal rule as the FTC explained it in September 2025. Some states give you more rights.

## Recipe: pasta, with real recipes shown: [about 83% Human](https://www.pangram.com/history/fdbaf4ea-1370-4cad-8631-354a9236232e)

> Buttons and Bows Pasta
>
> Makes four servings of 2 cups each.
>
> Ingredients
>
> For the pasta and vegetables, you will need 2 cups (8 ounces) of dry whole-wheat bowtie pasta (also called farfalle), 1 tablespoon of olive oil, 1 teaspoon of minced garlic (about 1 clove), and a 16-ounce bag of frozen peas and carrots.
>
> **For the sauce, use 2 cups of low-sodium chicken broth and 2 tablespoons of cornstarch. You will also need 1 tablespoon of fresh parsley, rinsed, dried and chopped, or 1 teaspoon of dried parsley.** **Rinse 1 medium lemon and grate its zest (about 1 teaspoon). Have ready 1/4 teaspoon of ground black pepper.**
>
> Directions
>
> In a 4-quart saucepan, bring 3 quarts of water to a boil over high heat. Add the pasta and cook for the time specified on the package, then drain.
>
> While the pasta cooks, warm the olive oil and garlic in a large sauté pan over medium heat until the garlic is soft but not brown. Add the peas and carrots and cook gently until the vegetables are hot.
>
> In a bowl, mix the chicken broth and cornstarch well. Pour the mixture into the pan with the vegetables and bring to a boil. Let the sauce simmer gently for 1 minute.
>
> Add the parsley, drained pasta, lemon zest and black pepper to the vegetables and sauce. Toss gently and continue cooking until the pasta is hot.

## Recipe: salmon, with real recipes shown: [about 44% Human](https://www.pangram.com/history/8fab4ca4-f48b-47d7-b118-0ffae9973e2c)

> Baked Salmon Dijon
>
> Preparation time: 10 minutes  
> Cooking time: 20 minutes  
> Makes six portions.
>
> Heat the oven to 400 °F.
>
> To prepare the sauce, rinse and finely chop the scallions (green onions). In a small bowl, whisk together 1 cup of fat-free sour cream, 2 teaspoons of dried dill, 3 tablespoons of the chopped scallions, 2 tablespoons of Dijon mustard and 2 tablespoons of lemon juice.
>
> Lightly coat a baking sheet with cooking spray. **Cut 1½ pounds of salmon fillet into six portions of 4 ounces each and place them skin side down on the baking sheet.** **Sprinkle the ½ teaspoon of garlic powder and the ½ teaspoon of black pepper over the fish, then spread the mustard and dill sauce over each portion.**
>
> **Bake for about 20 minutes, until each piece is opaque in the center and flakes easily when tested with a fork at its thickest part.** **Before removing the salmon from the oven, make sure each portion has reached an internal temperature of at least 145 °F.**
>
> **Serve immediately.**

## Rule explained: hedges, with real guidance shown: [about 36% Human](https://www.pangram.com/history/9ebe1bf7-a0d5-49c9-b91b-7ee35d0139b6)

> Based on the 2017 government guidance for England, not the law itself.
>
> The council only steps in once you have tried to settle the problem with your neighbour, and can refuse a complaint if you have not taken every reasonable step to do so. You must own or live in the affected home and the hedge must be on land someone else owns or occupies.
>
> Which hedges count?
>
> A high hedge is a line of two or more trees or shrubs, mostly evergreen or semi-evergreen, over 2 metres high and forming a barrier to light or access. A single tree or shrub does not count. Semi-evergreen plants keep some live or green leaves all year; beech and hornbeam are not semi-evergreen as the leaves they keep in winter are dead.
>
> **Height is measured from the ground, usually at the base of the trunk, but from natural ground level if the hedge is on a bank or in a raised bed.**
>
> **The hedge need not block all light or access: how much it blocks, allowing for gaps, is a matter of judgement. There is no set gap size, but if gaps higher than 2 metres from the ground are so large that the hedge no longer blocks much, it is not a high hedge.**
>
> **Making a complaint**
>
> **The council deals with height-related problems, not problems caused by roots, such as subsidence. Complain in writing.** **There is usually a fee, which may be lower for people on low incomes and is not usually refunded, whoever is right.**
>
> **The council tells your neighbour about the complaint, asks for their side and sends an officer to look.** **It decides whether the height harms the reasonable enjoyment of your home or garden. There is no deadline for the decision.**
>
> **If action is needed, the council issues a remedial notice. It can order the hedge cut to a specified height and kept there. It cannot order its removal, anything that would kill it or a cut below 2 metres.**
>
> **Failure to comply with the notice is an offence, with a fine of up to £1,000.** **You and your neighbour can each appeal against the council's decision to the Planning Inspectorate.**
