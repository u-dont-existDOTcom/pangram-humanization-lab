# one round of pt144 unattended: the editor reads the other tries, takes the best, three rounds of editor and writer, texts put together and committed.   bash ptround.sh N RUN NN
cd ~/claude-work/hip-test/run3; N=$1; R=$2; C=$3; U=units144-r$N.json
python3 loop90.py askall $U raw c90/t$N-askall.json && python3 askplan.py c90/t$N-askall.json c90/t$N-askans.json codex:gpt-6.2-sol 1 8 && python3 loop90.py choose $U raw c90/t$N-askans.json c90/t$N-ans1.json || exit 1
bash loop3b.sh $U t$N $R || exit 1
python3 pt144.py put $U checks$C.json && cd ../repo && git fetch -q origin claude/notes85 && git checkout -q -f --detach FETCH_HEAD && T=state/generation/bigger-rewriter-20261226 && cp ../run3/checks$C.json ../run3/win*.json $T/ && git add $T/checks$C.json $T/win*.json && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Pass and be true, round $N (checks$C)" && git push -q origin HEAD:refs/heads/claude/notes85; echo "ROUND READY $(git rev-parse HEAD) $(date -u +%T)"
