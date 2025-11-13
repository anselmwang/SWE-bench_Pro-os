```
cd merge_to_internal_eval
uv venv .venv
source .venv/bin/activate
mkdir -p data_for_merge
mkdir -p data_for_merge/eval_run
python generate_golden_data.py
```

```
python swe_bench_pro_eval_simple.py \
    --raw_sample_path=data_for_merge/swe_bench_pro_full.csv \
    --patch_path=data_for_merge/gold_patches.json \
    --output_dir=data_for_merge/eval_run \
    --scripts_dir=run_scripts \
    --num_workers=1 \
    --dockerhub_username=jefzda \
    --use_local_docker
```