from src.recommender import load_songs, score_song, recommend_songs


def make_test_songs():
    return [
        {
            "id": 1,
            "title": "Test Pop Track",
            "artist": "Test Artist",
            "genre": "pop",
            "mood": "happy",
            "energy": 0.8,
            "tempo_bpm": 120,
            "valence": 0.9,
            "danceability": 0.8,
            "acousticness": 0.2,
        },
        {
            "id": 2,
            "title": "Chill Lofi Loop",
            "artist": "Test Artist",
            "genre": "lofi",
            "mood": "chill",
            "energy": 0.4,
            "tempo_bpm": 80,
            "valence": 0.6,
            "danceability": 0.5,
            "acousticness": 0.9,
        },
    ]


def make_test_user():
    return {
        "favorite_genre": "pop",
        "favorite_mood": "happy",
        "target_energy": 0.8,
        "target_valence": 0.9,
        "target_danceability": 0.8,
        "target_acousticness": 0.2,
        "target_tempo_bpm": 120,
    }


def test_recommend_songs_returns_top_k_sorted_by_score():
    songs = make_test_songs()
    user = make_test_user()

    results = recommend_songs(user, songs, k=2)

    assert len(results) == 2
    assert results[0][1] >= results[1][1]
    top_song, _, _ = results[0]
    assert top_song["genre"] == "pop"
    assert top_song["mood"] == "happy"


def test_score_song_reasons_include_genre_and_mood_match():
    songs = make_test_songs()
    user = make_test_user()

    score, reasons = score_song(user, songs[0], tempo_range=(80, 120))

    assert score > 0
    assert any("genre match" in reason for reason in reasons)
    assert any("mood match" in reason for reason in reasons)


def test_score_song_awards_no_genre_or_mood_bonus_on_mismatch():
    songs = make_test_songs()
    user = make_test_user()

    _, reasons = score_song(user, songs[1], tempo_range=(80, 120))

    assert not any("genre match" in reason for reason in reasons)
    assert not any("mood match" in reason for reason in reasons)


def test_load_songs_reads_real_catalog():
    songs = load_songs("data/songs.csv")

    assert len(songs) == 20
    assert songs[0]["title"] == "Sunrise City"
    assert all("genre" in song and "mood" in song for song in songs)
