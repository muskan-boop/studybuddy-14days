# Day 3 - Comparing LLM Models

## Objective

The objective of Day 3 was to compare different
Large Language Models (LLMs) based on their
response time and answer quality.

## Models Used

1. Large Groq - Cloud-based model
2. Small Groq - Cloud-based model
3. Qwen 2.5:3B - Local model using Ollama

## Prompts Used

1. Explain the difference between Artificial Intelligence,
   Machine Learning and Deep Learning with examples.

2. A student studies for 2 hours every day for 7 days.
   Calculate the total study hours and explain.

3. Write a Python function to check whether a number
   is prime. Explain the logic.

## Response Time Comparison

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average |
|---|---:|---:|---:|---:|
| Large Groq | 2.36s | 0.87s | 1.94s | 1.72s |
| Small Groq | 1.34s | 0.56s | 1.68s | 1.19s |
| Local Ollama | 44.70s | 11.55s | 37.97s | 31.41s |

## Quality Score Comparison

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average |
|---|---:|---:|---:|---:|
| Large Groq | 4 | 5 | 5 | 4.67 |
| Small Groq | 3 | 4 | 5 | 4.00 |
| Local Ollama | 4 | 5 | 4 | 4.33 |

## Observations

- Small Groq was the fastest model.
- Large Groq achieved the highest average quality score.
- Local Ollama provided good answers but took more time.
- Cloud-based models were significantly faster in this experiment.

## Conclusion

This experiment helped me understand that different
LLMs have different performance characteristics.

Model selection depends on the requirements of an
application, including response speed, answer quality
and available computational resources.

A faster model is not always the most accurate model.
Therefore, selecting an appropriate LLM requires
balancing performance and quality.