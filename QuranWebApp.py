
import streamlit as stream
import requests as requ

stream.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Amiri&display=swap');

html, body, [class*="css"]  {
    font-family: 'Amiri Quran', serif;
}

/* Arabic Quran text */
.arabic-text {
    direction: rtl;
    text-align: right;
    font-size: 24px;
    line-height: 2.2;
    margin-bottom: 10px;
}

/* Translation text (optional) */
.translation-text {
    direction: ltr;
    text-align: left;
    font-size: 16px;
    color: #444;
    margin-bottom: 25px;
}

</style>
""", unsafe_allow_html=True)

stream.title("Quran Web App")

#Quran App by Surah

url = "http://api.alquran.cloud/v1/surah"
responseSurah = requ.get(url).json()["data"]
#write in a way 1.Surahname Arabic name
SurahName =[f"{SURAH["number"]} . {SURAH["englishName"]} {SURAH["name"]}"for SURAH in responseSurah]
#SurahTrans =[f"{SURAH["englishNameTranslation"]}"for SURAH in responseSurah]
#Drop down Box/////        
SelectSurah = stream.selectbox("Choose Surah", SurahName)


#stream.write(responseSurah)

url2 = f"http://api.alquran.cloud/v1/surah/{SelectSurah}/ar.alafasy"
responseAyah = requ.get(url2).json()["data"]["ayahs"]

for ayah in responseAyah:
    stream.markdown(f"<div class='arabic-text'>{ayah['text']}</div>", unsafe_allow_html=True)
    #stream.write(ayah["text"])
    stream.audio(ayah["audio"])
    #stream.audio(ayah("audio"))

# for translation in SurahTrans:
#     stream.write(translation)    