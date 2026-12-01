def assessLoanQualification(creditScore, minimumCutoff):
    return creditScore >= minimumCutoff

print("Applicant 1:", assessLoanQualification(740, 700))
print("Applicant 2:", assessLoanQualification(680, 700))
print("Applicant 3:", assessLoanQualification(700, 700))