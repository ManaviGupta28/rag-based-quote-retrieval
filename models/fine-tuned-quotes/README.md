---
tags:
- sentence-transformers
- sentence-similarity
- feature-extraction
- dense
- generated_from_trainer
- dataset_size:100
- loss:MultipleNegativesRankingLoss
base_model: sentence-transformers/all-MiniLM-L6-v2
widget:
- source_sentence: Quotes about art by Thomas Merton ,
  sentences:
  - 'Quote: "Perhaps one did not want to be loved so much as to be understood." |
    Author: George Orwell, | Tags: truth'
  - 'Quote: "God, but life is loneliness, despite all the opiates, despite the shrill
    tinsel gaiety of "parties" with no purpose, despite the false grinning faces we
    all wear. And when at last you find someone to whom you feel you can pour out
    your soul, you stop in shock at the words you utter - they are so rusty, so ugly,
    so meaningless and feeble from being kept in the small cramped dark inside you
    so long. Yes, there is joy, fulfillment and companionship - but the loneliness
    of the soul in its appalling self-consciousness is horrible and overpowering."
    | Author: Sylvia Plath, | Tags: grief, loneliness'
  - 'Quote: "Art enables us to find ourselves and lose ourselves at the same time."
    | Author: Thomas Merton , | Tags: art'
- source_sentence: Quotes about amnesia, humor by Steven Wright
  sentences:
  - 'Quote: "You cannot protect yourself from sadness without protecting yourself
    from happiness." | Author: Jonathan Safran Foer | Tags: happiness, sadness'
  - 'Quote: "I am not proud, but I am happy; and happiness blinds, I think, more than
    pride." | Author: Alexandre Dumas, | Tags: happiness, pride'
  - 'Quote: "Right now Iâ€™m having amnesia and dÃ©jÃ vu at the same time. I think
    Iâ€™ve forgotten this before." | Author: Steven Wright | Tags: amnesia, humor,
    memory'
- source_sentence: Quotes about courage, dignity by Coco Chanel
  sentences:
  - 'Quote: "When one door of happiness closes, another opens; but often we look so
    long at the closed door that we do not see the one which has been opened for us."
    | Author: Helen Keller | Tags: inspirational'
  - 'Quote: "That''s the thing about books. They let you travel without moving your
    feet." | Author: Jhumpa Lahiri, | Tags: books'
  - 'Quote: "The most courageous act is still to think for yourself. Aloud." | Author:
    Coco Chanel | Tags: courage, dignity, empowerment, freedom, independence, individuality,
    judgment, self-determination, speaking-out, thought'
- source_sentence: Quotes about wisdom by J.R.R. Tolkien,
  sentences:
  - 'Quote: "Only the dead have seen the end of war." | Author: Plato | Tags: dead,
    life-lessons, war, warriors'
  - 'Quote: "It''s a dangerous business, Frodo, going out your door. You step onto
    the road, and if you don''t keep your feet, there''s no knowing where you might
    be swept off to." | Author: J.R.R. Tolkien, | Tags: wisdom'
  - 'Quote: "Look again at that dot. That''s here. That''s home. That''s us. On it
    everyone you love, everyone you know, everyone you ever heard of, every human
    being who ever was, lived out their lives. The aggregate of our joy and suffering,
    thousands of confident religions, ideologies, and economic doctrines, every hunter
    and forager, every hero and coward, every creator and destroyer of civilization,
    every king and peasant, every young couple in love, every mother and father, hopeful
    child, inventor and explorer, every teacher of morals, every corrupt politician,
    every "superstar," every "supreme leader," every saint and sinner in the history
    of our species lived there-on a mote of dust suspended in a sunbeam.The Earth
    is a very small stage in a vast cosmic arena. Think of the endless cruelties visited
    by the inhabitants of one corner of this pixel on the scarcely distinguishable
    inhabitants of some other corner, how frequent their misunderstandings, how eager
    they are to kill one another, how fervent their hatreds. Think of the rivers of
    blood spilled by all those generals and emperors so that, in glory and triumph,
    they could become the momentary masters of a fraction of a dot.Our posturings,
    our imagined self-importance, the delusion that we have some privileged position
    in the Universe, are challenged by this point of pale light. Our planet is a lonely
    speck in the great enveloping cosmic dark. In our obscurity, in all this vastness,
    there is no hint that help will come from elsewhere to save us from ourselves.The
    Earth is the only world known so far to harbor life. There is nowhere else, at
    least in the near future, to which our species could migrate. Visit, yes. Settle,
    not yet. Like it or not, for the moment the Earth is where we make our stand.It
    has been said that astronomy is a humbling and character-building experience.
    There is perhaps no better demonstration of the folly of human conceits than this
    distant image of our tiny world. To me, it underscores our responsibility to deal
    more kindly with one another, and to preserve and cherish the pale blue dot, the
    only home we''ve ever known." | Author: Carl Sagan, | Tags: earth, perspective,
    space'
- source_sentence: Quotes about falling, knowing by Hayley Williams
  sentences:
  - 'Quote: "â€ŽLife is a shipwreck, but we must not forget to sing in the lifeboats."
    | Author: Voltaire | Tags: inspirational'
  - 'Quote: "Without you in my arms, I feel an emptiness in my soul. I find myself
    searching the crowds for your face - I know it''s an impossibility, but I cannot
    help myself." | Author: Nicholas Sparks, | Tags: grief, love'
  - 'Quote: "Sometimes it takes a good fall to really know where you stand" | Author:
    Hayley Williams | Tags: falling, knowing, lesson-on-living, life, paramore, singer,
    stand, success, truth, understanding'
pipeline_tag: sentence-similarity
library_name: sentence-transformers
metrics:
- cosine_accuracy@1
- cosine_accuracy@3
- cosine_accuracy@5
- cosine_accuracy@10
- cosine_precision@1
- cosine_precision@3
- cosine_precision@5
- cosine_precision@10
- cosine_recall@1
- cosine_recall@3
- cosine_recall@5
- cosine_recall@10
- cosine_ndcg@10
- cosine_mrr@10
- cosine_map@100
model-index:
- name: SentenceTransformer based on sentence-transformers/all-MiniLM-L6-v2
  results:
  - task:
      type: information-retrieval
      name: Information Retrieval
    dataset:
      name: Unknown
      type: unknown
    metrics:
    - type: cosine_accuracy@1
      value: 1.0
      name: Cosine Accuracy@1
    - type: cosine_accuracy@3
      value: 1.0
      name: Cosine Accuracy@3
    - type: cosine_accuracy@5
      value: 1.0
      name: Cosine Accuracy@5
    - type: cosine_accuracy@10
      value: 1.0
      name: Cosine Accuracy@10
    - type: cosine_precision@1
      value: 1.0
      name: Cosine Precision@1
    - type: cosine_precision@3
      value: 0.33333333333333337
      name: Cosine Precision@3
    - type: cosine_precision@5
      value: 0.2
      name: Cosine Precision@5
    - type: cosine_precision@10
      value: 0.1
      name: Cosine Precision@10
    - type: cosine_recall@1
      value: 1.0
      name: Cosine Recall@1
    - type: cosine_recall@3
      value: 1.0
      name: Cosine Recall@3
    - type: cosine_recall@5
      value: 1.0
      name: Cosine Recall@5
    - type: cosine_recall@10
      value: 1.0
      name: Cosine Recall@10
    - type: cosine_ndcg@10
      value: 1.0
      name: Cosine Ndcg@10
    - type: cosine_mrr@10
      value: 1.0
      name: Cosine Mrr@10
    - type: cosine_map@100
      value: 1.0
      name: Cosine Map@100
---

# SentenceTransformer based on sentence-transformers/all-MiniLM-L6-v2

This is a [sentence-transformers](https://www.SBERT.net) model finetuned from [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2). It maps sentences & paragraphs to a 384-dimensional dense vector space and can be used for semantic textual similarity, semantic search, paraphrase mining, text classification, clustering, and more.

## Model Details

### Model Description
- **Model Type:** Sentence Transformer
- **Base model:** [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) <!-- at revision c9745ed1d9f207416be6d2e6f8de32d1f16199bf -->
- **Maximum Sequence Length:** 256 tokens
- **Output Dimensionality:** 384 dimensions
- **Similarity Function:** Cosine Similarity
<!-- - **Training Dataset:** Unknown -->
<!-- - **Language:** Unknown -->
<!-- - **License:** Unknown -->

### Model Sources

- **Documentation:** [Sentence Transformers Documentation](https://sbert.net)
- **Repository:** [Sentence Transformers on GitHub](https://github.com/huggingface/sentence-transformers)
- **Hugging Face:** [Sentence Transformers on Hugging Face](https://huggingface.co/models?library=sentence-transformers)

### Full Model Architecture

```
SentenceTransformer(
  (0): Transformer({'max_seq_length': 256, 'do_lower_case': False, 'architecture': 'BertModel'})
  (1): Pooling({'word_embedding_dimension': 384, 'pooling_mode_cls_token': False, 'pooling_mode_mean_tokens': True, 'pooling_mode_max_tokens': False, 'pooling_mode_mean_sqrt_len_tokens': False, 'pooling_mode_weightedmean_tokens': False, 'pooling_mode_lasttoken': False, 'include_prompt': True})
  (2): Normalize()
)
```

## Usage

### Direct Usage (Sentence Transformers)

First install the Sentence Transformers library:

```bash
pip install -U sentence-transformers
```

Then you can load this model and run inference.
```python
from sentence_transformers import SentenceTransformer

# Download from the 🤗 Hub
model = SentenceTransformer("sentence_transformers_model_id")
# Run inference
sentences = [
    'Quotes about falling, knowing by Hayley Williams',
    'Quote: "Sometimes it takes a good fall to really know where you stand" | Author: Hayley Williams | Tags: falling, knowing, lesson-on-living, life, paramore, singer, stand, success, truth, understanding',
    'Quote: "Without you in my arms, I feel an emptiness in my soul. I find myself searching the crowds for your face - I know it\'s an impossibility, but I cannot help myself." | Author: Nicholas Sparks, | Tags: grief, love',
]
embeddings = model.encode(sentences)
print(embeddings.shape)
# [3, 384]

# Get the similarity scores for the embeddings
similarities = model.similarity(embeddings, embeddings)
print(similarities)
# tensor([[1.0000, 0.8083, 0.2570],
#         [0.8083, 1.0000, 0.2616],
#         [0.2570, 0.2616, 1.0000]])
```

<!--
### Direct Usage (Transformers)

<details><summary>Click to see the direct usage in Transformers</summary>

</details>
-->

<!--
### Downstream Usage (Sentence Transformers)

You can finetune this model on your own dataset.

<details><summary>Click to expand</summary>

</details>
-->

<!--
### Out-of-Scope Use

*List how the model may foreseeably be misused and address what users ought not to do with the model.*
-->

## Evaluation

### Metrics

#### Information Retrieval

* Evaluated with [<code>InformationRetrievalEvaluator</code>](https://sbert.net/docs/package_reference/sentence_transformer/evaluation.html#sentence_transformers.evaluation.InformationRetrievalEvaluator)

| Metric              | Value   |
|:--------------------|:--------|
| cosine_accuracy@1   | 1.0     |
| cosine_accuracy@3   | 1.0     |
| cosine_accuracy@5   | 1.0     |
| cosine_accuracy@10  | 1.0     |
| cosine_precision@1  | 1.0     |
| cosine_precision@3  | 0.3333  |
| cosine_precision@5  | 0.2     |
| cosine_precision@10 | 0.1     |
| cosine_recall@1     | 1.0     |
| cosine_recall@3     | 1.0     |
| cosine_recall@5     | 1.0     |
| cosine_recall@10    | 1.0     |
| **cosine_ndcg@10**  | **1.0** |
| cosine_mrr@10       | 1.0     |
| cosine_map@100      | 1.0     |

<!--
## Bias, Risks and Limitations

*What are the known or foreseeable issues stemming from this model? You could also flag here known failure cases or weaknesses of the model.*
-->

<!--
### Recommendations

*What are recommendations with respect to the foreseeable issues? For example, filtering explicit content.*
-->

## Training Details

### Training Dataset

#### Unnamed Dataset

* Size: 100 training samples
* Columns: <code>sentence_0</code> and <code>sentence_1</code>
* Approximate statistics based on the first 100 samples:
  |         | sentence_0                                                                       | sentence_1                                                                          |
  |:--------|:---------------------------------------------------------------------------------|:------------------------------------------------------------------------------------|
  | type    | string                                                                           | string                                                                              |
  | details | <ul><li>min: 8 tokens</li><li>mean: 12.0 tokens</li><li>max: 21 tokens</li></ul> | <ul><li>min: 23 tokens</li><li>mean: 58.11 tokens</li><li>max: 256 tokens</li></ul> |
* Samples:
  | sentence_0                                                    | sentence_1                                                                                                                                                                                                              |
  |:--------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
  | <code>Quotes about grief, grieving by JosÃ© N. Harris,</code> | <code>Quote: "Tears shed for another person are not a sign of weakness. They are a sign of a pure heart." \| Author: JosÃ© N. Harris, \| Tags: grief, grieving, hope, loss, love, pain, sadness, strength, tears</code> |
  | <code>Quotes about heart, mind by Milan Kundera,</code>       | <code>Quote: "When the heart speaks, the mind finds it indecent to object." \| Author: Milan Kundera, \| Tags: heart, mind</code>                                                                                       |
  | <code>Quotes about love by Rita Mae Brown,</code>             | <code>Quote: "Sorrow is how we learn to love. Your heart isn't breaking. It hurts because it's getting larger. The larger it gets, the more love it holds." \| Author: Rita Mae Brown, \| Tags: love</code>             |
* Loss: [<code>MultipleNegativesRankingLoss</code>](https://sbert.net/docs/package_reference/sentence_transformer/losses.html#multiplenegativesrankingloss) with these parameters:
  ```json
  {
      "scale": 20.0,
      "similarity_fct": "cos_sim",
      "gather_across_devices": false
  }
  ```

### Training Hyperparameters
#### Non-Default Hyperparameters

- `per_device_train_batch_size`: 16
- `per_device_eval_batch_size`: 16
- `num_train_epochs`: 1
- `multi_dataset_batch_sampler`: round_robin

#### All Hyperparameters
<details><summary>Click to expand</summary>

- `overwrite_output_dir`: False
- `do_predict`: False
- `eval_strategy`: no
- `prediction_loss_only`: True
- `per_device_train_batch_size`: 16
- `per_device_eval_batch_size`: 16
- `per_gpu_train_batch_size`: None
- `per_gpu_eval_batch_size`: None
- `gradient_accumulation_steps`: 1
- `eval_accumulation_steps`: None
- `torch_empty_cache_steps`: None
- `learning_rate`: 5e-05
- `weight_decay`: 0.0
- `adam_beta1`: 0.9
- `adam_beta2`: 0.999
- `adam_epsilon`: 1e-08
- `max_grad_norm`: 1
- `num_train_epochs`: 1
- `max_steps`: -1
- `lr_scheduler_type`: linear
- `lr_scheduler_kwargs`: {}
- `warmup_ratio`: 0.0
- `warmup_steps`: 0
- `log_level`: passive
- `log_level_replica`: warning
- `log_on_each_node`: True
- `logging_nan_inf_filter`: True
- `save_safetensors`: True
- `save_on_each_node`: False
- `save_only_model`: False
- `restore_callback_states_from_checkpoint`: False
- `no_cuda`: False
- `use_cpu`: False
- `use_mps_device`: False
- `seed`: 42
- `data_seed`: None
- `jit_mode_eval`: False
- `bf16`: False
- `fp16`: False
- `fp16_opt_level`: O1
- `half_precision_backend`: auto
- `bf16_full_eval`: False
- `fp16_full_eval`: False
- `tf32`: None
- `local_rank`: 0
- `ddp_backend`: None
- `tpu_num_cores`: None
- `tpu_metrics_debug`: False
- `debug`: []
- `dataloader_drop_last`: False
- `dataloader_num_workers`: 0
- `dataloader_prefetch_factor`: None
- `past_index`: -1
- `disable_tqdm`: False
- `remove_unused_columns`: True
- `label_names`: None
- `load_best_model_at_end`: False
- `ignore_data_skip`: False
- `fsdp`: []
- `fsdp_min_num_params`: 0
- `fsdp_config`: {'min_num_params': 0, 'xla': False, 'xla_fsdp_v2': False, 'xla_fsdp_grad_ckpt': False}
- `fsdp_transformer_layer_cls_to_wrap`: None
- `accelerator_config`: {'split_batches': False, 'dispatch_batches': None, 'even_batches': True, 'use_seedable_sampler': True, 'non_blocking': False, 'gradient_accumulation_kwargs': None}
- `parallelism_config`: None
- `deepspeed`: None
- `label_smoothing_factor`: 0.0
- `optim`: adamw_torch_fused
- `optim_args`: None
- `adafactor`: False
- `group_by_length`: False
- `length_column_name`: length
- `project`: huggingface
- `trackio_space_id`: trackio
- `ddp_find_unused_parameters`: None
- `ddp_bucket_cap_mb`: None
- `ddp_broadcast_buffers`: False
- `dataloader_pin_memory`: True
- `dataloader_persistent_workers`: False
- `skip_memory_metrics`: True
- `use_legacy_prediction_loop`: False
- `push_to_hub`: False
- `resume_from_checkpoint`: None
- `hub_model_id`: None
- `hub_strategy`: every_save
- `hub_private_repo`: None
- `hub_always_push`: False
- `hub_revision`: None
- `gradient_checkpointing`: False
- `gradient_checkpointing_kwargs`: None
- `include_inputs_for_metrics`: False
- `include_for_metrics`: []
- `eval_do_concat_batches`: True
- `fp16_backend`: auto
- `push_to_hub_model_id`: None
- `push_to_hub_organization`: None
- `mp_parameters`: 
- `auto_find_batch_size`: False
- `full_determinism`: False
- `torchdynamo`: None
- `ray_scope`: last
- `ddp_timeout`: 1800
- `torch_compile`: False
- `torch_compile_backend`: None
- `torch_compile_mode`: None
- `include_tokens_per_second`: False
- `include_num_input_tokens_seen`: no
- `neftune_noise_alpha`: None
- `optim_target_modules`: None
- `batch_eval_metrics`: False
- `eval_on_start`: False
- `use_liger_kernel`: False
- `liger_kernel_config`: None
- `eval_use_gather_object`: False
- `average_tokens_across_devices`: True
- `prompts`: None
- `batch_sampler`: batch_sampler
- `multi_dataset_batch_sampler`: round_robin
- `router_mapping`: {}
- `learning_rate_mapping`: {}

</details>

### Training Logs
| Epoch | Step | cosine_ndcg@10 |
|:-----:|:----:|:--------------:|
| 1.0   | 7    | 1.0            |


### Framework Versions
- Python: 3.10.0
- Sentence Transformers: 5.2.0
- Transformers: 4.57.3
- PyTorch: 2.9.1+cpu
- Accelerate: 1.12.0
- Datasets: 4.4.2
- Tokenizers: 0.22.2

## Citation

### BibTeX

#### Sentence Transformers
```bibtex
@inproceedings{reimers-2019-sentence-bert,
    title = "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks",
    author = "Reimers, Nils and Gurevych, Iryna",
    booktitle = "Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing",
    month = "11",
    year = "2019",
    publisher = "Association for Computational Linguistics",
    url = "https://arxiv.org/abs/1908.10084",
}
```

#### MultipleNegativesRankingLoss
```bibtex
@misc{henderson2017efficient,
    title={Efficient Natural Language Response Suggestion for Smart Reply},
    author={Matthew Henderson and Rami Al-Rfou and Brian Strope and Yun-hsuan Sung and Laszlo Lukacs and Ruiqi Guo and Sanjiv Kumar and Balint Miklos and Ray Kurzweil},
    year={2017},
    eprint={1705.00652},
    archivePrefix={arXiv},
    primaryClass={cs.CL}
}
```

<!--
## Glossary

*Clearly define terms in order to be accessible across audiences.*
-->

<!--
## Model Card Authors

*Lists the people who create the model card, providing recognition and accountability for the detailed work that goes into its construction.*
-->

<!--
## Model Card Contact

*Provides a way for people who have updates to the Model Card, suggestions, or questions, to contact the Model Card authors.*
-->