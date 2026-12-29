# polls run_s5.log and post-processes each clip as soon as it is ready
declare -A W L
add(){ W[$1]=$2; L[$1]="$3"; }
add p_bph piyush "Doctor, kai logon ko raat mein do-teen baar uthna padta hai, aur peshaab ki dhaar bhi patli ho jaati hai. Kya yeh prostate cancer hota hai?"
add d_bph1 pradhan "Zyadatar baar yeh BPH hota hai, yaani umar ke saath prostate ka badhna. Yeh cancer nahi hai, aur isse cancer ka khatra bhi nahi badhta."
add d_bph2 pradhan "Par lakshan ek jaise ho sakte hain, isliye ek baar doctor ko dikhana zaroori hai."
add p_ilaaj piyush "Toh ilaaj kya hota hai?"
add d_bph3a pradhan "Zyadatar mareezon mein dawai se kaam chal jaata hai."
add d_bph3b pradhan "Operation tab, jab dawai se faayda na ho, ya peshaab rukne lage, baar-baar infection ho, ya bladder mein pathri ban jaaye."
add p_listen3 none x
add p_q1s piyush "Doctor, log peshaab ki dikkat ko aksar taal dete hain. Aisa kaun sa sign hai, jise kabhi ignore nahi karna chahiye?"
add p_listen1s none x
add p_q2s piyush "Aur agar dard na ho, tab toh log aur bhi lapravah ho jaate honge?"
add p_q3s piyush "Toh karna kya chahiye?"
add p_listen2s none x
add p_psas piyush "Doctor, PSA ka naam bahut sunte hain. Yeh hota kya hai, aur kise karwana chahiye?"
add p_psa2s piyush "Aur agar PSA zyada aaye, toh matlab cancer?"
done=" p_prev d_prev "
while ! grep -q S5DONE run_s5.log || [ "$(echo $done | wc -w)" -lt 16 ]; do
  for k in "${!W[@]}"; do
    case "$done" in *" $k "*) continue;; esac
    if grep -q "^$k ready" run_s5.log; then bash post.sh $k "${W[$k]}" "${L[$k]}" > out/post_$k.log 2>&1; done="$done$k "; echo "$k posted" >> autopost.log; fi
    if grep -q "^$k failed" run_s5.log; then done="$done$k "; echo "$k FAILED" >> autopost.log; fi
  done
  sleep 15
done
echo ALLPOSTED >> autopost.log
