window.NANO_REPLAY_PLAN={
  "revision": "3adf61e154c3fe3fca428ad6bc3818b27a3b8291",
  "orderKind": "dependency-informed learning replay, not runtime or git history",
  "phases": [
    {
      "name": "Repository foundations",
      "ids": [
        ".gitattributes#L1-L3",
        ".gitignore#L1-L12"
      ]
    },
    {
      "name": "Data and tokenization",
      "ids": [
        "data/shakespeare_char/prepare.py#L1-L10",
        "data/shakespeare_char/prepare.py#L12-L17",
        "data/shakespeare_char/prepare.py#L19-L21",
        "data/shakespeare_char/prepare.py#L23-L27",
        "data/shakespeare_char/prepare.py#L29-L31",
        "data/shakespeare_char/prepare.py#L32-L33",
        "data/shakespeare_char/prepare.py#L34-L35",
        "data/shakespeare_char/prepare.py#L37-L40",
        "data/shakespeare_char/prepare.py#L42-L46",
        "data/shakespeare_char/prepare.py#L48-L52",
        "data/shakespeare_char/prepare.py#L54-L68",
        "data/shakespeare/prepare.py#L1-L4",
        "data/shakespeare/prepare.py#L6-L11",
        "data/shakespeare/prepare.py#L13-L17",
        "data/shakespeare/prepare.py#L19-L24",
        "data/shakespeare/prepare.py#L26-L33",
        "data/openwebtext/prepare.py#L1-L8",
        "data/openwebtext/prepare.py#L10-L17",
        "data/openwebtext/prepare.py#L19-L19",
        "data/openwebtext/prepare.py#L21-L40",
        "data/openwebtext/prepare.py#L42-L48",
        "data/openwebtext/prepare.py#L50-L56",
        "data/openwebtext/prepare.py#L58-L81"
      ]
    },
    {
      "name": "GPT architecture and forward pass",
      "ids": [
        "model.py#L1-L16",
        "model.py#L108-L116",
        "model.py#L18-L19",
        "model.py#L21-L24",
        "model.py#L26-L27",
        "model.py#L29-L29",
        "model.py#L31-L50",
        "model.py#L52-L76",
        "model.py#L78-L78",
        "model.py#L80-L85",
        "model.py#L87-L92",
        "model.py#L94-L94",
        "model.py#L96-L101",
        "model.py#L103-L106",
        "model.py#L118-L118",
        "model.py#L162-L168",
        "model.py#L150-L160",
        "model.py#L120-L148",
        "model.py#L170-L193",
        "model.py#L195-L204"
      ]
    },
    {
      "name": "Training settings and overrides",
      "ids": [
        "train.py#L1-L33",
        "train.py#L34-L41",
        "train.py#L42-L45",
        "train.py#L46-L50",
        "train.py#L51-L56",
        "train.py#L57-L63",
        "train.py#L64-L68",
        "train.py#L69-L72",
        "train.py#L73-L75",
        "configurator.py#L1-L18",
        "configurator.py#L20-L47",
        "config/train_shakespeare_char.py#L1-L37",
        "config/train_gpt2.py#L1-L25",
        "config/finetune_shakespeare.py#L1-L25",
        "config/eval_gpt2.py#L1-L8",
        "config/eval_gpt2_medium.py#L1-L8",
        "config/eval_gpt2_large.py#L1-L8",
        "config/eval_gpt2_xl.py#L1-L8"
      ]
    },
    {
      "name": "Training setup, optimization and evaluation",
      "ids": [
        "train.py#L76-L79",
        "train.py#L81-L102",
        "train.py#L104-L106",
        "train.py#L107-L112",
        "train.py#L114-L115",
        "train.py#L116-L131",
        "train.py#L133-L135",
        "train.py#L137-L144",
        "train.py#L146-L158",
        "train.py#L159-L181",
        "model.py#L206-L261",
        "train.py#L182-L188",
        "train.py#L189-L193",
        "train.py#L195-L196",
        "model.py#L263-L287",
        "train.py#L198-L202",
        "train.py#L204-L208",
        "train.py#L210-L212",
        "train.py#L214-L228",
        "train.py#L230-L242",
        "model.py#L289-L303",
        "train.py#L244-L247",
        "train.py#L249-L255",
        "train.py#L257-L260",
        "train.py#L262-L265",
        "train.py#L266-L273",
        "train.py#L274-L286",
        "train.py#L287-L288",
        "train.py#L290-L305",
        "train.py#L306-L314",
        "train.py#L316-L329",
        "train.py#L331-L333",
        "train.py#L335-L336"
      ]
    },
    {
      "name": "Inference and generation",
      "ids": [
        "model.py#L305-L330",
        "sample.py#L1-L9",
        "sample.py#L11-L24",
        "sample.py#L26-L32",
        "sample.py#L34-L46",
        "sample.py#L47-L49",
        "sample.py#L51-L52",
        "sample.py#L53-L54",
        "sample.py#L56-L74",
        "sample.py#L76-L81",
        "sample.py#L83-L89"
      ]
    },
    {
      "name": "Benchmarking",
      "ids": [
        "bench.py#L1-L9",
        "bench.py#L11-L22",
        "bench.py#L24-L30",
        "bench.py#L32-L48",
        "bench.py#L50-L58",
        "bench.py#L60-L60",
        "bench.py#L62-L64",
        "bench.py#L66-L94",
        "bench.py#L96-L117"
      ]
    },
    {
      "name": "Research and scaling laws",
      "ids": [
        "transformer_sizing.ipynb#L18-L20",
        "transformer_sizing.ipynb#L27-L42",
        "transformer_sizing.ipynb#L74-L117",
        "transformer_sizing.ipynb#L134-L143",
        "transformer_sizing.ipynb#L166-L169",
        "transformer_sizing.ipynb#L214-L259",
        "transformer_sizing.ipynb#L274-L288",
        "transformer_sizing.ipynb#L311-L323",
        "transformer_sizing.ipynb#L346-L356",
        "scaling_laws.ipynb#L16-L21",
        "scaling_laws.ipynb#L49-L70",
        "scaling_laws.ipynb#L85-L104",
        "scaling_laws.ipynb#L122-L128",
        "scaling_laws.ipynb#L147-L152",
        "scaling_laws.ipynb#L177-L216",
        "scaling_laws.ipynb#L369-L415",
        "scaling_laws.ipynb#L461-L495",
        "scaling_laws.ipynb#L539-L560",
        "scaling_laws.ipynb#L588-L606",
        "scaling_laws.ipynb#L625-L637",
        "scaling_laws.ipynb#L662-L690",
        "scaling_laws.ipynb#L705-L713",
        "scaling_laws.ipynb#L731-L743",
        "scaling_laws.ipynb#L758-L762"
      ]
    }
  ],
  "prerequisites": [
    {
      "before": "model.py#L108-L116",
      "after": "model.py#L31-L50",
      "reason": "GPTConfig fields are consumed by attention constructor."
    },
    {
      "before": "model.py#L108-L116",
      "after": "model.py#L80-L85",
      "reason": "GPTConfig fields are consumed by MLP constructor."
    },
    {
      "before": "model.py#L108-L116",
      "after": "model.py#L96-L101",
      "reason": "GPTConfig is passed to Transformer block submodules."
    },
    {
      "before": "model.py#L108-L116",
      "after": "model.py#L120-L148",
      "reason": "GPT constructor consumes configuration."
    },
    {
      "before": "model.py#L162-L168",
      "after": "model.py#L120-L148",
      "reason": "GPT.__init__ passes _init_weights as callback to self.apply."
    },
    {
      "before": "model.py#L150-L160",
      "after": "model.py#L120-L148",
      "reason": "GPT.__init__ calls get_num_params; parameter count itself reads initialized transformer state at runtime."
    },
    {
      "before": "model.py#L120-L148",
      "after": "model.py#L170-L193",
      "reason": "Forward pass uses embeddings and blocks created in constructor."
    },
    {
      "before": "model.py#L120-L148",
      "after": "train.py#L146-L158",
      "reason": "Training instantiates the GPT implementation."
    },
    {
      "before": "model.py#L120-L148",
      "after": "train.py#L159-L181",
      "reason": "Checkpoint branch instantiates GPT before loading weights."
    },
    {
      "before": "model.py#L120-L148",
      "after": "model.py#L206-L261",
      "reason": "Pretrained loader instantiates GPT."
    },
    {
      "before": "train.py#L73-L75",
      "after": "configurator.py#L20-L47",
      "reason": "Default settings precede the learning of globals override behavior."
    },
    {
      "before": "configurator.py#L20-L47",
      "after": "train.py#L76-L79",
      "reason": "Training explicitly runs configurator.py."
    },
    {
      "before": "train.py#L34-L41",
      "after": "config/train_shakespeare_char.py#L1-L37",
      "reason": "Preset overrides training settings; teach defaults first."
    },
    {
      "before": "config/train_shakespeare_char.py#L1-L37",
      "after": "train.py#L76-L79",
      "reason": "Review available optional presets before applying override logic in train.py."
    },
    {
      "before": "train.py#L34-L41",
      "after": "config/train_gpt2.py#L1-L25",
      "reason": "Preset overrides training settings; teach defaults first."
    },
    {
      "before": "config/train_gpt2.py#L1-L25",
      "after": "train.py#L76-L79",
      "reason": "Review available optional presets before applying override logic in train.py."
    },
    {
      "before": "train.py#L34-L41",
      "after": "config/finetune_shakespeare.py#L1-L25",
      "reason": "Preset overrides training settings; teach defaults first."
    },
    {
      "before": "config/finetune_shakespeare.py#L1-L25",
      "after": "train.py#L76-L79",
      "reason": "Review available optional presets before applying override logic in train.py."
    },
    {
      "before": "train.py#L34-L41",
      "after": "config/eval_gpt2.py#L1-L8",
      "reason": "Preset overrides training settings; teach defaults first."
    },
    {
      "before": "config/eval_gpt2.py#L1-L8",
      "after": "train.py#L76-L79",
      "reason": "Review available optional presets before applying override logic in train.py."
    },
    {
      "before": "train.py#L34-L41",
      "after": "config/eval_gpt2_medium.py#L1-L8",
      "reason": "Preset overrides training settings; teach defaults first."
    },
    {
      "before": "config/eval_gpt2_medium.py#L1-L8",
      "after": "train.py#L76-L79",
      "reason": "Review available optional presets before applying override logic in train.py."
    },
    {
      "before": "train.py#L34-L41",
      "after": "config/eval_gpt2_large.py#L1-L8",
      "reason": "Preset overrides training settings; teach defaults first."
    },
    {
      "before": "config/eval_gpt2_large.py#L1-L8",
      "after": "train.py#L76-L79",
      "reason": "Review available optional presets before applying override logic in train.py."
    },
    {
      "before": "train.py#L34-L41",
      "after": "config/eval_gpt2_xl.py#L1-L8",
      "reason": "Preset overrides training settings; teach defaults first."
    },
    {
      "before": "config/eval_gpt2_xl.py#L1-L8",
      "after": "train.py#L76-L79",
      "reason": "Review available optional presets before applying override logic in train.py."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L48-L52",
      "after": "train.py#L116-L131",
      "reason": "Prepared binary tokens illustrate get_batch input."
    },
    {
      "before": "data/shakespeare/prepare.py#L26-L33",
      "after": "train.py#L116-L131",
      "reason": "Prepared BPE binary tokens illustrate get_batch input."
    },
    {
      "before": "data/openwebtext/prepare.py#L58-L81",
      "after": "train.py#L116-L131",
      "reason": "Prepared OpenWebText binaries are default dataset input."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L54-L68",
      "after": "train.py#L137-L144",
      "reason": "Character metadata writer precedes vocabulary metadata reader."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L54-L68",
      "after": "sample.py#L56-L74",
      "reason": "Character metadata writer precedes tokenizer selection."
    },
    {
      "before": "model.py#L263-L287",
      "after": "train.py#L198-L202",
      "reason": "Training creates optimizer via GPT.configure_optimizers."
    },
    {
      "before": "model.py#L289-L303",
      "after": "train.py#L316-L329",
      "reason": "Training reports GPT MFU."
    },
    {
      "before": "train.py#L274-L286",
      "after": "sample.py#L34-L46",
      "reason": "Training checkpoint writer precedes inference checkpoint reader; existing checkpoints can be used independently."
    },
    {
      "before": "model.py#L305-L330",
      "after": "sample.py#L83-L89",
      "reason": "Sampling invokes GPT.generate."
    },
    {
      "before": "configurator.py#L1-L18",
      "after": "configurator.py#L20-L47",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L1-L10",
      "after": "data/shakespeare_char/prepare.py#L12-L17",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L12-L17",
      "after": "data/shakespeare_char/prepare.py#L19-L21",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L19-L21",
      "after": "data/shakespeare_char/prepare.py#L23-L27",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L23-L27",
      "after": "data/shakespeare_char/prepare.py#L29-L31",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L29-L31",
      "after": "data/shakespeare_char/prepare.py#L32-L33",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L32-L33",
      "after": "data/shakespeare_char/prepare.py#L34-L35",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L34-L35",
      "after": "data/shakespeare_char/prepare.py#L37-L40",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L37-L40",
      "after": "data/shakespeare_char/prepare.py#L42-L46",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L42-L46",
      "after": "data/shakespeare_char/prepare.py#L48-L52",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare_char/prepare.py#L48-L52",
      "after": "data/shakespeare_char/prepare.py#L54-L68",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare/prepare.py#L1-L4",
      "after": "data/shakespeare/prepare.py#L6-L11",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare/prepare.py#L6-L11",
      "after": "data/shakespeare/prepare.py#L13-L17",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare/prepare.py#L13-L17",
      "after": "data/shakespeare/prepare.py#L19-L24",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/shakespeare/prepare.py#L19-L24",
      "after": "data/shakespeare/prepare.py#L26-L33",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/openwebtext/prepare.py#L1-L8",
      "after": "data/openwebtext/prepare.py#L10-L17",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/openwebtext/prepare.py#L10-L17",
      "after": "data/openwebtext/prepare.py#L19-L19",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/openwebtext/prepare.py#L19-L19",
      "after": "data/openwebtext/prepare.py#L21-L40",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/openwebtext/prepare.py#L21-L40",
      "after": "data/openwebtext/prepare.py#L42-L48",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/openwebtext/prepare.py#L42-L48",
      "after": "data/openwebtext/prepare.py#L50-L56",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "data/openwebtext/prepare.py#L50-L56",
      "after": "data/openwebtext/prepare.py#L58-L81",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L1-L33",
      "after": "train.py#L34-L41",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L34-L41",
      "after": "train.py#L42-L45",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L42-L45",
      "after": "train.py#L46-L50",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L46-L50",
      "after": "train.py#L51-L56",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L51-L56",
      "after": "train.py#L57-L63",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L57-L63",
      "after": "train.py#L64-L68",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L64-L68",
      "after": "train.py#L69-L72",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L69-L72",
      "after": "train.py#L73-L75",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L73-L75",
      "after": "train.py#L76-L79",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L76-L79",
      "after": "train.py#L81-L102",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L81-L102",
      "after": "train.py#L104-L106",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L104-L106",
      "after": "train.py#L107-L112",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L107-L112",
      "after": "train.py#L114-L115",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L114-L115",
      "after": "train.py#L116-L131",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L116-L131",
      "after": "train.py#L133-L135",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L133-L135",
      "after": "train.py#L137-L144",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L137-L144",
      "after": "train.py#L146-L158",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L146-L158",
      "after": "train.py#L159-L181",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L159-L181",
      "after": "train.py#L182-L188",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L182-L188",
      "after": "train.py#L189-L193",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L189-L193",
      "after": "train.py#L195-L196",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L195-L196",
      "after": "train.py#L198-L202",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L198-L202",
      "after": "train.py#L204-L208",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L204-L208",
      "after": "train.py#L210-L212",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L210-L212",
      "after": "train.py#L214-L228",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L214-L228",
      "after": "train.py#L230-L242",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L230-L242",
      "after": "train.py#L244-L247",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L244-L247",
      "after": "train.py#L249-L255",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L249-L255",
      "after": "train.py#L257-L260",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L257-L260",
      "after": "train.py#L262-L265",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L262-L265",
      "after": "train.py#L266-L273",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L266-L273",
      "after": "train.py#L274-L286",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L274-L286",
      "after": "train.py#L287-L288",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L287-L288",
      "after": "train.py#L290-L305",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L290-L305",
      "after": "train.py#L306-L314",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L306-L314",
      "after": "train.py#L316-L329",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L316-L329",
      "after": "train.py#L331-L333",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "train.py#L331-L333",
      "after": "train.py#L335-L336",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "sample.py#L1-L9",
      "after": "sample.py#L11-L24",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "sample.py#L11-L24",
      "after": "sample.py#L26-L32",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "sample.py#L26-L32",
      "after": "sample.py#L34-L46",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "sample.py#L34-L46",
      "after": "sample.py#L47-L49",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "sample.py#L47-L49",
      "after": "sample.py#L51-L52",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "sample.py#L51-L52",
      "after": "sample.py#L53-L54",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "sample.py#L53-L54",
      "after": "sample.py#L56-L74",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "sample.py#L56-L74",
      "after": "sample.py#L76-L81",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "sample.py#L76-L81",
      "after": "sample.py#L83-L89",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "bench.py#L1-L9",
      "after": "bench.py#L11-L22",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "bench.py#L11-L22",
      "after": "bench.py#L24-L30",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "bench.py#L24-L30",
      "after": "bench.py#L32-L48",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "bench.py#L32-L48",
      "after": "bench.py#L50-L58",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "bench.py#L50-L58",
      "after": "bench.py#L60-L60",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "bench.py#L60-L60",
      "after": "bench.py#L62-L64",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "bench.py#L62-L64",
      "after": "bench.py#L66-L94",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "bench.py#L66-L94",
      "after": "bench.py#L96-L117",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "transformer_sizing.ipynb#L18-L20",
      "after": "transformer_sizing.ipynb#L27-L42",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "transformer_sizing.ipynb#L27-L42",
      "after": "transformer_sizing.ipynb#L74-L117",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "transformer_sizing.ipynb#L74-L117",
      "after": "transformer_sizing.ipynb#L134-L143",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "transformer_sizing.ipynb#L134-L143",
      "after": "transformer_sizing.ipynb#L166-L169",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "transformer_sizing.ipynb#L166-L169",
      "after": "transformer_sizing.ipynb#L214-L259",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "transformer_sizing.ipynb#L214-L259",
      "after": "transformer_sizing.ipynb#L274-L288",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "transformer_sizing.ipynb#L274-L288",
      "after": "transformer_sizing.ipynb#L311-L323",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "transformer_sizing.ipynb#L311-L323",
      "after": "transformer_sizing.ipynb#L346-L356",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L16-L21",
      "after": "scaling_laws.ipynb#L49-L70",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L49-L70",
      "after": "scaling_laws.ipynb#L85-L104",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L85-L104",
      "after": "scaling_laws.ipynb#L122-L128",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L122-L128",
      "after": "scaling_laws.ipynb#L147-L152",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L147-L152",
      "after": "scaling_laws.ipynb#L177-L216",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L177-L216",
      "after": "scaling_laws.ipynb#L369-L415",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L369-L415",
      "after": "scaling_laws.ipynb#L461-L495",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L461-L495",
      "after": "scaling_laws.ipynb#L539-L560",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L539-L560",
      "after": "scaling_laws.ipynb#L588-L606",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L588-L606",
      "after": "scaling_laws.ipynb#L625-L637",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L625-L637",
      "after": "scaling_laws.ipynb#L662-L690",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L662-L690",
      "after": "scaling_laws.ipynb#L705-L713",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L705-L713",
      "after": "scaling_laws.ipynb#L731-L743",
      "reason": "Preserve source-local procedural/cell reading order."
    },
    {
      "before": "scaling_laws.ipynb#L731-L743",
      "after": "scaling_laws.ipynb#L758-L762",
      "reason": "Preserve source-local procedural/cell reading order."
    }
  ]
};
