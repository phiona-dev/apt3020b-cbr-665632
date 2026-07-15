# System Name: YourShamba-YourPride

case_base = [
    {
        "case_id": 1,
        "crop_type": "Maize",
        "leaf_appearance": "Yellowing edges",
        "soil_moisture": "Low",
        "pest_presence": False,
        "growth_stage": "Vegetative",
        "affected_plant_percentage": 15,
        "solution": "Adjust Watering Cycle: Modify the irrigation schedule immediately (either deep-watering to combat dry spells or reducing frequency to prevent root rot)."
    },
    {
        "case_id": 2,
        "crop_type": "Tomato",
        "leaf_appearance": "Dark spots with halos",
        "soil_moisture": "Optimal",
        "pest_presence": False,
        "growth_stage": "Flowering",
        "affected_plant_percentage": 8,
        "solution": "Quarantine & Prune: Manually cut away heavily diseased foliage or completely uproot infected specimens to create a containment barrier."
    },
    {
        "case_id": 3,
        "crop_type": "Beans",
        "leaf_appearance": "White powdery coating",
        "soil_moisture": "High",
        "pest_presence": False,
        "growth_stage": "Vegetative",
        "affected_plant_percentage": 30,
        "solution": "Quarantine & Prune: Manually cut away heavily diseased foliage or completely uproot infected specimens to create a containment barrier."
    },
    {
        "case_id": 4,
        "crop_type": "Potato",
        "leaf_appearance": "Tiny holes in leaves",
        "soil_moisture": "Optimal",
        "pest_presence": True,
        "growth_stage": "Vegetative",
        "affected_plant_percentage": 12,
        "solution": "Apply Organic Bio-Pesticide: Apply targeted neem-oil or organic soap sprays during early morning hours to eliminate active insects while protecting beneficial pollinators."
    },
    {
        "case_id": 5,
        "crop_type": "Maize",
        "leaf_appearance": "Wilting & drooping",
        "soil_moisture": "Low",
        "pest_presence": False,
        "growth_stage": "Seedling",
        "affected_plant_percentage": 40,
        "solution": "Adjust Watering Cycle: Modify the irrigation schedule immediately (either deep-watering to combat dry spells or reducing frequency to prevent root rot)."
    },
    {
        "case_id": 6,
        "crop_type": "Tomato",
        "leaf_appearance": "Yellowing & curling",
        "soil_moisture": "Optimal",
        "pest_presence": True,
        "growth_stage": "Flowering",
        "affected_plant_percentage": 65,
        "solution": "Escalate to Extension Officer: Take clear photos of the damage and contact the local sub-county agricultural extension office for an on-site soil or tissue test due to high risk of crop loss."
    },
    {
        "case_id": 7,
        "crop_type": "Beans",
        "leaf_appearance": "Drooping & yellowing",
        "soil_moisture": "High",
        "pest_presence": False,
        "growth_stage": "Seedling",
        "affected_plant_percentage": 50,
        "solution": "Escalate to Extension Officer: Take clear photos of the damage and contact the local sub-county agricultural extension office for an on-site soil or tissue test due to high risk of crop loss."
    },
    {
        "case_id": 8,
        "crop_type": "Cabbage",
        "leaf_appearance": "Large chewed margins",
        "soil_moisture": "Optimal",
        "pest_presence": True,
        "growth_stage": "Vegetative",
        "affected_plant_percentage": 25,
        "solution": "Apply Organic Bio-Pesticide: Apply targeted neem-oil or organic soap sprays during early morning hours to eliminate active insects while protecting beneficial pollinators."
    }
]

#prompt user to input their crop details
def get_new_case():
    print("\n--- YourShamba-YourPride ---")
    
    crop_type = input("Enter crop type (e.g., Maize, Tomato, Beans, Cabbage): ").strip().capitalize()
    leaf_appearance = input("Enter leaf appearance / symptom (e.g., yellowing edges, dark spots with halos): ").strip().lower()
    soil_moisture = input("Enter soil moisture level (Low, Optimal, High): ").strip().capitalize()
    pest_input = input("Are pests present? (Yes/No): ").strip().lower()
    pest_presence = True if pest_input in ["yes", "y", "true"] else False
    growth_stage = input("Enter growth stage (Seedling, Vegetative, Flowering): ").strip().capitalize()
    
    try:
        affected_plant_percentage = int(input("Enter affected plant percentage (0-100): ").strip())
    except ValueError:
        print("Invalid input. Defaulting 'Affected Plant Percentage' to 0%.")
        affected_plant_percentage = 0
        
    new_case = {
        "crop_type": crop_type,
        "leaf_appearance": leaf_appearance,
        "soil_moisture": soil_moisture,
        "pest_presence": pest_presence,
        "growth_stage": growth_stage,
        "affected_plant_percentage": affected_plant_percentage
    }
    return new_case

def calculate_similarity(new_case, previous_case):
    """
    Calculates the raw similarity score between a new case (query) 
    and a historical case in the case base based on a weighted system.
    
    Maximum possible raw score: 11 points.
    """
    score = 0.0
    
    #Same Crop Type (Weight: 3 points)
    if new_case["crop_type"].lower() == previous_case["crop_type"].lower():
        score += 3.0
        
    #Same Leaf Appearance / Symptom (Weight: 3 points)
    if new_case["leaf_appearance"].lower() == previous_case["leaf_appearance"].lower():
        score += 3.0
        
    #Same Pest Presence (Weight: 2 points)
    if new_case["pest_presence"] == previous_case["pest_presence"]:
        score += 2.0
        
    #Same Soil Moisture Level (Weight: 1.5 points)
    if new_case["soil_moisture"].lower() == previous_case["soil_moisture"].lower():
        score += 1.5
        
    #Same Growth Stage (Weight: 1.0 point)
    if new_case["growth_stage"].lower() == previous_case["growth_stage"].lower():
        score += 1.0
        
    #Affected Plant Percentage (Weight: 0.5 points)
    diff = abs(new_case["affected_plant_percentage"] - previous_case["affected_plant_percentage"])
    if diff <= 10:
        score += 0.5  #Very close match
    elif diff <= 25:
        score += 0.25 #Moderately close match
        
    return score


def retrieve_best_case(new_case):
    """
    Compares the new case with all historical cases in the case base.
    Identifies the case with the highest similarity score, calculates 
    the match percentage, and prints the matching case details.
    Returns:
        tuple: (best_case_dictionary, best_score, similarity_percentage)
    """
    # The maximum possible raw score in our design is 11.0 points
    MAXIMUM_SCORE = 11.0
    
    best_case = None
    best_score = -1.0  # Set to a negative value to ensure any match is higher
    
    # Iterate through all cases to find the highest score
    for previous_case in case_base:
        current_score = calculate_similarity(new_case, previous_case)
        
        # Track the best matching case
        if current_score > best_score:
            best_score = current_score
            best_case = previous_case

    # Calculate similarity percentage
    similarity_percentage = (best_score / MAXIMUM_SCORE) * 100
    
    # Format and print the output exactly as requested
    print("\n                MOST SIMILAR CASE                 ")
    print("==================================================")
    if best_case is not None:
        print(f"Case ID: {best_case['case_id']}")
        print(f"Crop Type: {best_case['crop_type']}")
        print(f"Leaf Appearance: {best_case['leaf_appearance']}")
        print(f"Similarity Score: {best_score} / {MAXIMUM_SCORE}")
        print(f"Match Percentage: {similarity_percentage:.1f}%")
        print(f"Previous Solution: {best_case['solution']}")
    else:
        print("No cases found in the Case Base.")
    print("==================================================\n")
    
    return best_case, best_score, similarity_percentage

def reuse_and_revise_solution(best_case):
    """
    Presents the historical solution to the user.
    If the user confirms it works, it is reused.
    Otherwise, the user is prompted to input a customized, revised solution.
    
    Returns:
        str: The final solution to be retained.
    """
    # Display the solution retrieved from the best case
    print(f"\nSuggested Action Plan:")
    print(f"--> {best_case['solution']}")
    print("-" * 50)
    
    # Query the user for feedback
    answer = input("Did the suggested solution work? Enter yes or no: ").strip().lower()
    
    #Handle user decision (Reuse or Revise)
    if answer in ["yes", "y"]:
        print("\n[System Update] Great! Reusing the historical solution for this case.")
        final_solution = best_case["solution"]
    else:
        print("\n[System Update] Let's customize the treatment plan.")
        final_solution = input("Enter the revised solution: ").strip()
        
    print(f"Final Solution to apply: {final_solution}")
    print("-" * 50 + "\n")
    
    return final_solution

def retain_new_case(new_case, final_solution):
    """
    Appends the finalized, solved case to the active case base 
    with a new case ID and the resolved solution.
    """
    #Assign a new sequential case ID
    new_case["case_id"] = len(case_base) + 1
    
    #Attach the final (potentially revised) solution
    new_case["solution"] = final_solution
    
    #Append the complete case to the case base list
    case_base.append(new_case)
    
    #Display confirmation exactly as requested
    print("New case retained successfully.")
    print(f"Total number of cases: {len(case_base)}")
    print("-" * 50 + "\n")
    

def run_test():
    print(f"\n-----------Running Test Case-------------")
    
    new_case = get_new_case()
    
    best_case, score, percentage = retrieve_best_case(new_case)
    final_solution = reuse_and_revise_solution(best_case)
    retain_new_case(new_case, final_solution)
    
print("Welcome to the YourShamba-YourPride SmartCBR Advisor.")
run_test()