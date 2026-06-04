# Hugging Face Inference Demo  
  
Runs image classification using EfficientNet-B0 from Hugging Face Hub.

## Model  
google/efficientnet-b0 — pretrained on ImageNet  

## Example Output  
Top predictions:  
  mosquito net: 0.0579  
  diaper, nappy, napkin: 0.0537  
  mask: 0.0290  
  
## How to Run  
pip install transformers torch Pillow accelerate  
python hf_inference.py  
  
## Note  
Low confidence scores are expected when using an ImageNet model on non-standard images. The pipeline structure remains the same for domain-specific fine-tuned models.  
