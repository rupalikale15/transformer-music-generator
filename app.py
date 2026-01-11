import glob
import streamlit as st
import os, glob, random
import numpy as np
import tensorflow as tf
from music21 import converter, instrument, note, chord, stream
from tensorflow.keras.layers import Input, Dense, Dropout, Embedding, LayerNormalization, MultiHeadAttention
from tensorflow.keras.models import Model

st.set_page_config(page_title="🎵 AI Music Generator", layout="centered")
st.title("🎵 Transformer Music Generator")

DATA_PATH = "data/midi_songs/2004/**/*"



OUTPUT_PATH = "output/generated_music.mid"
SEQ_LEN = 100

@st.cache_resource
def load_data():
    notes = []
    files = glob.glob(DATA_PATH, recursive=True)

    st.write("📂 Total files found:", len(files))

    for file in files:
        if not file.lower().endswith((".mid", ".midi")):
            continue

        try:
            midi = converter.parse(file)
        except Exception:
            continue

        parts = instrument.partitionByInstrument(midi)
        elements = parts.parts[0].recurse() if parts else midi.flat.notes

        for el in elements:
            if isinstance(el, note.Note):
                notes.append(str(el.pitch))
            elif isinstance(el, chord.Chord):
                notes.append('.'.join(str(n) for n in el.normalOrder))

    return notes

notes = load_data()
st.success(f"🎵 Total notes loaded: {len(notes)}")

vocab = sorted(set(notes))
note_to_int = {n:i for i,n in enumerate(vocab)}
int_to_note = dict(enumerate(vocab))

def build_model():
    inputs = Input(shape=(SEQ_LEN,))
    x = Embedding(len(vocab), 256)(inputs)
    attn = MultiHeadAttention(num_heads=8, key_dim=256)(x, x)
    x = LayerNormalization()(x + attn)
    x = Dense(512, activation="relu")(x)
    x = Dropout(0.3)(x)
    outputs = Dense(len(vocab), activation="softmax")(x[:, -1])
    model = Model(inputs, outputs)
    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-4),
        loss="sparse_categorical_crossentropy"
    )
    return model

if st.button("🎼 Train & Generate Music"):
    X, y = [], []
    for i in range(len(notes) - SEQ_LEN):
        X.append([note_to_int[n] for n in notes[i:i+SEQ_LEN]])
        y.append(note_to_int[notes[i+SEQ_LEN]])

    X, y = np.array(X), np.array(y)

    with st.spinner("Training Transformer model..."):
        model = build_model()
        model.fit(X, y, epochs=15, batch_size=128)

    pattern = random.choice(X).tolist()
    output_notes = []

    for _ in range(300):
        pred = model.predict(np.array([pattern[-SEQ_LEN:]]), verbose=0)
        idx = np.argmax(pred)
        output_notes.append(int_to_note[idx])
        pattern.append(idx)

    offset = 0
    music = []
    for p in output_notes:
        if "." in p:
            c = chord.Chord([note.Note(int(n)) for n in p.split('.')])
            c.offset = offset
            music.append(c)
        else:
            n = note.Note(p)
            n.offset = offset
            music.append(n)
        offset += 0.5

    os.makedirs("output", exist_ok=True)
    stream.Stream(music).write("midi", OUTPUT_PATH)

    st.success("🎉 Music Generated!")
    audio_file = open(OUTPUT_PATH, "rb")
    st.audio(audio_file.read(), format="audio/midi")
