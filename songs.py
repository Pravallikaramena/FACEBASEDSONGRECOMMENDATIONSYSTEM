# songs.py

# Song list per emotion
SONGS = {
    "Happy": [
        ("Butta Bomma", "songs/Butta Bomma.mp3"),
        ("Naatu Naatu", "songs/Naatu Naatu.mp3"),
        ("Ramuloo Ramulaa", "songs/Ramuloo Ramulaa.mp3"),
        ("Saami Saami", "songs/Saami Saami.mp3"),
        ("Ra Ra Reddy", "songs/Ra Ra Reddy.mp3"),
        ("Saranga Dariya", "songs/Saranga Dariya.mp3"),
        ("Bullet Bandi", "songs/Bullet Bandi.mp3"),
        ("He's So Cute", "songs/He's So Cute.mp3"),
        ("Mind Block", "songs/Mind Block.mp3"),
        ("Cinema Choopistha Mava", "songs/Cinema Choopistha Mava.mp3"),
        ("Seeti Maar", "songs/Seeti Maar.mp3"),
        ("Blockbuster", "songs/Blockbuster.mp3"),
        ("Dhimak Kharaab", "songs/Dhimak Kharaab.mp3"),
        ("Boom Boom", "songs/Boom Boom (Anthuleni Premani).mp3"),
        ("Kalyani Vaccha Vacchaa", "songs/Kalyani Vaccha Vacchaa.mp3"),
        ("Ammaadu Let's Do Kummudu", "songs/Ammadu Lets Do Kummudu.mp3"),
        ("Swing Zara", "songs/Swing Zara.mp3"),
        ("Pala Pitta", "songs/Pala Pitta.mp3"),
    ],
    "Sad": [
        ("Selavanuko", "songs/Selavanuko-SenSongsMp3.Co.mp3"),
        ("Oosupodu", "songs/Oosupodu.mp3"),
        ("Priyathama Priyathama", "songs/Priyathama Priyathama.mp3"),
        ("Adigaa", "songs/Adigaa.mp3"),
        ("Gunde Lona", "songs/Gunde Lona.mp3"),
        ("Karige Loga", "songs/Karige Loga-SenSongsMp3.Co.mp3"),
        ("Vellipoke", "songs/Vellipoke.mp3"),
        ("Naa Bujji Thalli", "songs/Naa bujji Thalli.mp3"),
        ("Kanulanu Thaake", "songs/Kanulanu Thaake.mp3"),
        ("Oke Oka Jeevitham", "songs/Oke Oka Jeevitham.mp3"),
        ("Kani Penchina Maate", "songs/Kani Penchina Maate.mp3"),
        ("Mellaga Karagani", "songs/Mellaga Karagani.mp3"),
        ("Tanemandhe Tanemandhe", "songs/Tanemandhe Tanemandhe - SenSongsMp3.Co.mp3"),
        ("Enduku Chentaki", "songs/Enduku Chentaki  - SenSongsMp3.co.mp3"),
        ("Pranam Poye Badha", "songs/Pranam Poye Badha - SenSongsMp3.Co.mp3"),
    ],
    "Angry": [
        ("Hukoom (Jailer)", "songs/Hukoom.mp3"),
        ("Fear Song (Devara)", "songs/Fear.mp3"),
        ("Jai Balayya", "songs/Jai Balayya.mp3"),
        ("Pushpa Pushpa", "songs/Pushpa Pushpa.mp3"),
        ("Businessman Theme", "songs/Businessman Theme.mp3"),
        ("Mass Raja", "songs/Mass Raja.mp3"),
        ("Aravinda Sametha Title", "songs/Aravinda Sametha.mp3"),
        ("Pokiri Theme", "songs/Pokiri Theme.mp3"),
        ("Koppamga Kopamga", "songs/Koppamga Kopamga - SenSongsMp3.Co.mp3"),
        ("Kadhulu Kadhulu", "songs/Kadhulu Kadhulu __ SenSongsMp3.Com.mp3"),
        ("Legend", "songs/Legend.mp3"),
        ("Nippulaa Swasa Ga", "songs/Nippulaa Swasa Ga-SenSongsMp3.Co.mp3"),
    ],
    "Neutral": [
        ("Samajavaragamana", "songs/Samajavaragamana.mp3"),
        ("Aradhya", "songs/Aradhya.mp3"),
        ("Kalaavathi", "songs/Kalaavathi.mp3"),
        ("Srivalli", "songs/Srivalli.mp3"),
        ("Nee Kannu Neeli Samudram", "songs/Nee Kannu Neeli Samudram.mp3"),
        ("Life of Ram", "songs/Life of Ram.mp3"),
        ("Inthandham", "songs/Inthandham.mp3"),
        ("Manasa Manasa", "songs/Manasa Manasa.mp3"),
        ("Choosi Chudangane", "songs/Choosi Chudangane.mp3"),
        ("Undiporaadhey", "songs/Undiporaadhey.mp3"),
        ("Jala Jala Jalapaatham", "songs/Jala Jala Jalapaatham.mp3"),
        ("Ninnila", "songs/Ninnila - SenSongsMp3.Co.mp3"),
        ("Padi Padi Leche Manasu", "songs/Padi Padi Leche Manasu.mp3"),
        ("Yelo Yedarilo Vaana", "songs/Yelo Yedarilo Vaana - SenSongsMp3.Co.mp3"),
    ],
    "Fear": [
        ("Fear", "songs/Fear.mp3"),
        ("Hunter Vantaar", "songs/Hunter Vantaar.mp3"),
        ("Fire Storm", "songs/Fire Storm.mp3"),
    ],
}

# Track last song index used per mood
last_song_index = { mood: -1 for mood in SONGS.keys() }

def recommend_song(emotion):
    """
    Returns the next song in the queue for this emotion.
    Each snapshot advances to the next song.
    """
    songs = SONGS.get(emotion, [("Singari","songs/Singari.mp3")])
    
    # Get next song index
    idx = last_song_index.get(emotion, -1) + 1
    
    # Loop back if all songs are used
    if idx >= len(songs):
        idx = 0
    
    # Update last song index
    last_song_index[emotion] = idx
    
    # Return only that song in a list (to be compatible with result.html)
    return [songs[idx]]
