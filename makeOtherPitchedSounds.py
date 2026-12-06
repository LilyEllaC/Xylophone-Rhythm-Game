import librosa
import soundfile as sf

noteOptions=["Bb4", "B4", "C4", "Db4", "D4", "Eb4", "E4", "F4", "Gb4", "G4", "Ab5", "A5", "Bb5", "B5", "C5", "Db5", "D5", "Eb5", "E5", "F5", "Gb5", "G5", "Ab6", "A6"]


def makeCopy(originalSoundFile, notes):
    y, sr = librosa.load(originalSoundFile, sr = None)
    info = sf.info(originalSoundFile)
    print(f"Sample Rate: {info.samplerate}")
    print(f"Channels:    {info.channels}")
    print(f"Subtype:     {info.subtype}")   # e.g., PCM_16, PCM_24, FLOAT
    print(f"Format:      {info.format}")    # e.g., WAV
    sf.write(originalSoundFile[:originalSoundFile.find("/")+1]+"test.wav", y, sr,subtype=info.subtype)

    F0 =librosa.yin(y, fmin=librosa.note_to_hz('C2'), fmax=librosa.note_to_hz('C8'), sr=sr)
    # middle c is 60
    note_index =librosa.hz_to_midi(F0[0])
    # lets convert everything to low 
    target_note = librosa.note_to_midi('Bb5')

    #ybase = librosa.effects.pitch_shift(y, sr=sr, n_steps=target_note-note_index)
    ybase=y
    print(librosa.hz_to_note(F0[0]))
    for i in range(0, 24):
        yNew = librosa.effects.pitch_shift(ybase, sr=sr, n_steps=i)
        sf.write(originalSoundFile[:originalSoundFile.find("/")+1]+notes[i]+".wav", yNew, sr,subtype=info.subtype)



makeCopy("toySqueaks/pepperSqueak.wav", noteOptions)