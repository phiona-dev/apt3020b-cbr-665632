# ShambaCare SmartCBR Advisor

## Student Details

- **Name:** Phiona Beatrice Ndemaru
- **Student ID:** [Insert Your Student ID Here]
- **Course:** APT 3020B – Knowledge-Based Systems
- **Selected Scenario:** Scenario 4: Crop Disease Support

## Project Description

ShambaCare SmartCBR Advisor is a customized Case-Based Reasoning (CBR) desktop intelligence engine built to diagnose common crop issues and recommend precise agricultural actions. In smallholder and medium-scale farming environments, rapid diagnosis of crop stress (whether biotic like pests/fungi or abiotic like structural drought) is vital to preventing sudden yield loss.

This system maps user-submitted diagnostic observations against a verified local knowledge base of eight historical cases. By evaluating physical symptoms alongside situational parameters, ShambaCare provides actionable recommendations such as irrigation adjustments, organic spraying techniques, or referrals to agricultural extension officers to help farmers manage crop health effectively.

## Case-Based Reasoning Cycle

The system follows the four-step CBR cycle:

### Retrieve
The `retrieve_best_case()` function compares the user's input with all stored cases using a weighted similarity algorithm and retrieves the most similar case.

### Reuse
The `reuse_and_revise_solution()` function proposes the solution from the best-matching historical case for the current problem.

### Revise
If the suggested solution is unsuitable, the user can modify it to better fit the current farming situation.

### Retain
The `retain_new_case()` function stores the finalized case with a new unique `case_id`, allowing the knowledge base to grow over time.

## Case Attributes

The system evaluates six attributes:

1. **`crop_type` (Categorical):** Crop being diagnosed (e.g., Maize, Tomato, Beans, Cabbage).
2. **`leaf_appearance` (Categorical):** Visible symptoms on the leaves.
3. **`soil_moisture` (Ordinal):** Low, Optimal, or High.
4. **`pest_presence` (Boolean):** Indicates whether pests are present.
5. **`growth_stage` (Categorical):** Seedling, Vegetative, or Flowering.
6. **`affected_plant_percentage` (Numeric):** Percentage of plants affected by the problem.

## Similarity Scoring System

The system uses a weighted scoring framework with a maximum score of **11.0**.

| Attribute | Weight | Reason |
| :--- | ---: | :--- |
| Crop Type | 3.0 | Most important because diseases are crop-specific. |
| Leaf Appearance | 3.0 | Primary indicator of crop health. |
| Pest Presence | 2.0 | Distinguishes pest-related from non-pest issues. |
| Soil Moisture | 1.5 | Helps identify environmental causes. |
| Growth Stage | 1.0 | Provides additional context. |
| Affected Percentage | 0.5 | Used as a tie-breaker based on percentage difference. |

**Similarity Formula:**

\[
\text{Similarity Percentage} = \left(\frac{\text{Best Raw Score}}{11.0}\right) \times 100
\]

## How to Run the Project

1. Install Python 3.x.
2. Download the project file (`shambacare_cbr.py`) or open the Jupyter Notebook.
3. Open a terminal in the project folder and run:

```bash
python shambacare_cbr.py
```

4. Follow the prompts and enter the requested crop information.

## Test Cases

### Test Case 1: Tomato (Reuse)

- **Input:** Tomato, dark spots with halos, Optimal moisture, No pests, Vegetative stage, 10% affected.
- **Result:** Matches **Case ID 2** with **95.5% similarity (10.5/11.0)**.
- **Solution:** Quarantine and prune infected plants.
- **Outcome:** Solution reused and stored as a new case.

### Test Case 2: Maize (Revise)

- **Input:** Maize, yellowing edges, Low moisture, No pests, Seedling stage, 20% affected.
- **Result:** Matches **Case ID 1** with **95.5% similarity (10.5/11.0)**.
- **Suggested Solution:** Adjust the irrigation schedule.
- **Final Solution:** User revised the recommendation to use twice-daily drip irrigation for seedlings before retaining the new case.

## Lessons Learned

- **Weighted similarity improves accuracy:** Prioritizing important attributes produces more reliable diagnoses.
- **Different data types require different comparisons:** Categorical values use exact matching, while numeric values use distance-based similarity.
- **The complete CBR cycle enables continuous learning:** Revising and retaining cases allows the system to improve over time.