

def calculate_salary(fot0, k_plan, mrot):
    if fot0 < 0 or k_plan < 0 or mrot < 0:
        raise ValueError("Значения не могут быть отрицательными.")


    if k_plan >= 1.0:
        fot = fot0 * (1 + 0.25 * k_plan)
    else:
        fot = fot0

    mrot_part = mrot * 0.30
    excess_part = max(0, fot - mrot) * 0.15
    v_str = mrot_part + excess_part

    y = fot + v_str

    return fot, v_str, y