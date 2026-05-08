# Case Study

exams = ["AI", "ML", "Cyber"]
proctors = ["A", "B", "C"]

availability = {

    "A": ["AI", "Cyber"],
    "B": ["AI", "ML"],
    "C": ["ML", "Cyber"]

}

assignment = {}


def is_valid(exam, proctor):
    return exam in availability[proctor]


def backtrack(index):

    if index == len(exams):
        return True

    exam = exams[index]

    for proctor in proctors:

        if is_valid(exam, proctor) and proctor not in assignment.values():

            assignment[exam] = proctor

            if backtrack(index + 1):
                return True

            del assignment[exam]

    return False


if backtrack(0):
    print("Proctor Assignment:", assignment)

else:
    print("No valid assignment found")