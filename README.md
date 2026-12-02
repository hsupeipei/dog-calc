# dog-calc 狗狗減重熱量計算器

輸入「目標體重」與「飼料熱量」，算出每日目標熱量與食量。

## 原理

1. RER（靜止能量需求）= 70 × 目標體重(kg)^0.75
2. 每日熱量 = RER × 減重係數（狗約 0.8～1.0）
3. 每日食量(g) = 每日熱量 ÷ 飼料熱量(kcal/100g) × 100

## 使用

```bash
python3 dog_calc.py
```

範例：目標體重 16 kg、飼料 350 kcal/100g → 560 kcal/天、160 g/天（含零食）。

### 多種食物與自製食物

- **額外食物**：飼料之外的濕食、蔬菜等，輸入每日克數與熱量，主食會自動扣掉這些熱量，算出每餐各幾克。
- **自製食物**：主食熱量輸入 `r`，再依序輸入食材重量與熱量、煮好後總重，程式算出熱量密度。

## 體重紀錄

```bash
python3 weight_log.py add 19.6   # 記一筆（今天）
python3 weight_log.py show       # 顯示紀錄與每週減重 %
```

每週減 0.5～2% 為正常，超過 2% 或沒進展會有提醒。紀錄存在 `weights.csv`（不會上傳到 Git）。

## 測試

```bash
pip install pytest
pytest
```

每次 push 或 Pull Request 會由 GitHub Actions 自動執行。

## 貢獻

歡迎 Issue 與 Pull Request：

想補品種資料？直接改 `breeds.json` 發 Pull Request 即可。

1. Fork 並從 `main` 開 feature 分支
2. 修改後發 Pull Request，說明改了什麼、為什麼

## 注意

僅供估算參考。老年、慢性病或特殊生理期的寵物，請先由獸醫師評估。

## 授權

MIT License，見 [LICENSE](LICENSE)。
