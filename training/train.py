import os
import json
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import ReduceLROnPlateau, EarlyStopping
from PIL import ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True

# -----------------------------
# Paths
# -----------------------------
DATASET_DIR = "training/Electronics_data"
MODEL_PATH = "backend/model/ewaste_model.h5"
LABELS_PATH = "backend/model/labels.json"

# -----------------------------
# Image params
# -----------------------------
IMG_SIZE = (224, 224)
BATCH_SIZE = 32

# -----------------------------
# Data Augmentation
# -----------------------------
datagen = ImageDataGenerator(
    rescale=1.0/255,
    validation_split=0.2,
    rotation_range=30,
    width_shift_range=0.2,
    height_shift_range=0.2,
    zoom_range=0.3,
    shear_range=0.2,
    horizontal_flip=True,
    brightness_range=[0.7, 1.3],
    channel_shift_range=20.0,
    fill_mode="nearest"
)

train_data = datagen.flow_from_directory(
    DATASET_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training"
)

val_data = datagen.flow_from_directory(
    DATASET_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation"
)

# -----------------------------
# Load Pretrained Model
# -----------------------------
base_model = MobileNetV2(weights="imagenet", include_top=False, input_shape=(224,224,3))
base_model.trainable = True  # we will fine-tune top layers

# Freeze all layers first
for layer in base_model.layers[:-50]:
    layer.trainable = False

# -----------------------------
# Build Model
# -----------------------------
model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(512),
    layers.BatchNormalization(),
    layers.Activation("relu"),
    layers.Dropout(0.4),
    layers.Dense(len(train_data.class_indices), activation="softmax")
])

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-4),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# -----------------------------
# Callbacks
# -----------------------------
  
early_stop = EarlyStopping(
    monitor='val_loss', patience=6, restore_best_weights=True, verbose=1
)

# -----------------------------
# Train Model
# -----------------------------
history = model.fit(
    train_data,
    validation_data=val_data,
    epochs=30,
    callbacks=[reduce_lr, early_stop]
)

# -----------------------------
# Save Model & Labels
# -----------------------------
os.makedirs("backend/model", exist_ok=True)
model.save(MODEL_PATH)

with open(LABELS_PATH, "w") as f:
    json.dump(train_data.class_indices, f)

print("✅ Training complete. Model saved at", MODEL_PATH)
