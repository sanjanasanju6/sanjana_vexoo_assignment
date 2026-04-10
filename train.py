from transformers import Trainer, TrainingArguments, AutoTokenizer
from dataset import load_data
from model import load_model

train_data, test_data = load_data()

tokenizer = AutoTokenizer.from_pretrained("distilgpt2")

def tokenize(example):
    return tokenizer(
        example["question"],
        truncation=True,
        padding="max_length",
        max_length=128
    )

train_data = train_data.map(tokenize, batched=True)
test_data = test_data.map(tokenize, batched=True)

model = load_model()

training_args = TrainingArguments(
    output_dir="./results",
    per_device_train_batch_size=2,
    num_train_epochs=1,
    logging_steps=10
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_data
)

trainer.train()