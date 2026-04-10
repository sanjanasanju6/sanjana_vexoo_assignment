from transformers import AutoModelForCausalLM
from peft import LoraConfig, get_peft_model

def load_model():
    model = AutoModelForCausalLM.from_pretrained("distilgpt2")

    lora_config = LoraConfig(
        r=4,
        lora_alpha=8,
        target_modules=["c_attn"],
        lora_dropout=0.1
    )

    model = get_peft_model(model, lora_config)
    return model