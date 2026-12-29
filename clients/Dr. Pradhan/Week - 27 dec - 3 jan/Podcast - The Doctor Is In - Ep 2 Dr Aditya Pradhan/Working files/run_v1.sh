export PATH="C:/Users/Admin/AppData/Local/Temp/claude/s/974200786719/scratchpad/bin:$PATH"; export PYTHONIOENCODING=utf-8
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"; STT="C:/Users/Admin/Desktop/CLIENT/_tools/sttenv/Scripts/python.exe"
v(){ K=$1; W=$2; L=$3; "$PY" sts.py out/$K.wav $K $W "$L" --n 1 2>&1 | grep -E "ELEVEN|\.mp3|Error|quota" ; ffmpeg -loglevel error -y -i out/vo/${K}_1.mp3 out/vo/${K}_1.wav; echo "== $K"; "$STT" ../../../../../tools/stt.py --lang hi out/vo/${K}_1.wav 2>&1 | tail -2 | head -1; }
v d_stone2 pradhan "Kabhi shock wave se pathri todi jaati hai, kabhi patli doorbeen se nikaali jaati hai, aur badi pathri ke liye peeth mein ek chhota cheera lagta hai."
v p_dobara piyush "Aur pathri dobara na ho, uske liye kya karein?"
v d_stone3 pradhan "Roz zyada paani piyiye, itna ki peshaab halka peela ya saaf rahe. Namak kam khaiye. Garmi mein, ya paseena zyada aaye, toh paani aur badhaiye."
v p_rob piyush "Aur jab surgery zaroori ho, toh robotic aur open surgery mein kya farak hota hai?"
v d_rob1 pradhan "Open surgery ke muqable robotic mein khoon kam beh sakta hai, aur cheere chhote hote hain."
v d_rob2 pradhan "Hospital mein kam rukna padta hai, aur aam kaam par jaldi laut sakte hain. Recovery har mareez ke hisaab se alag hoti hai."
v p_close piyush "Toh teen baatein yaad rakhiye. Peshaab mein khoon ko kabhi taliye mat. PSA ka sirf ek number poori kahani nahi hai. Aur pathri ho ya prostate, pehle jaanch, phir ilaaj."
v d_bye pradhan "Thank you, Piyush. Apna khayal rakhiye."
ffmpeg -loglevel error -y -i out/vo/p_thanks_1.mp3 out/vo/p_thanks_1.wav; echo "== p_thanks"; "$STT" ../../../../../tools/stt.py --lang hi out/vo/p_thanks_1.wav 2>&1 | tail -2 | head -1
echo VDONE
