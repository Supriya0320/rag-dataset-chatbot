# Test Report

| # | Type | Question | Expected | Actual answer | Top retrieved (id, score) | Grounded / Status |
|---|------|----------|----------|---------------|---------------------------|-------------------|
| 1 | Factual | What courses are available? | Answer from record matching 'courses are available' | The college offers B.Tech (Computer Science, Electronics, Mechanical, Civil), MBA, and MCA programs. | #0 (0.70), #11 (0.34), #12 (0.34) | Pass |
| 2 | Factual | What is the admission process? | Answer from record matching 'admission process' | Admission is through an entrance examination followed by an online application, document verification and counselling. | #1 (0.83), #19 (0.53), #20 (0.50) | Pass |
| 3 | Factual | Does the college provide hostel facilities? | Answer from record matching 'hostel facilities' | Yes, separate hostels are available for boys and girls with Wi-Fi, mess and 24x7 security. | #5 (0.75), #21 (0.60), #12 (0.59) | Pass |
| 4 | Paraphrased | Which programs can students study? | Answer from record matching 'courses are available' | The college offers B.Tech (Computer Science, Electronics, Mechanical, Civil), MBA, and MCA programs. | #0 (0.41), #11 (0.31), #15 (0.31) | Pass |
| 5 | Factual | What is the placement support? | Answer from record matching 'placement support' | The college provides placement assistance through a dedicated training and placement cell that conducts aptitude training, mock interviews and campus drives. | #9 (0.73), #10 (0.43), #11 (0.29) | Pass |
| 6 | Paraphrased | Does the institution help students find jobs? | Answer from record matching 'placement support' | Yes, the placement cell helps arrange internships with partner companies and provides placement assistance to help students find jobs. | #24 (0.48), #9 (0.45), #11 (0.43) | Pass |
| 7 | Paraphrased | Explain the admission procedure. | Answer from record matching 'admission process' | The admission procedure consists of three main steps:   1. Entrance examination  2. Online application, document verification, and counselling. | #1 (0.76), #19 (0.51), #20 (0.43) | Pass |
| 8 | Factual | What facilities does the college offer? | Answer from record matching 'facilities does the college' | The college offers a central library, computer labs, sports ground, gymnasium, cafeteria, auditorium, and medical room. | #12 (0.76), #9 (0.60), #5 (0.55) | Pass |
| 9 | Factual | What is the B.Tech tuition fee? | Answer from record matching 'B.Tech tuition fee' | The B.Tech tuition fee is INR 1,20,000 per year. | #7 (0.78), #8 (0.57), #16 (0.48) | Pass |
| 10 | Out-of-dataset | What is the weather today? | Fallback: "I could not find this information in the provided dataset." | I could not find this information in the provided dataset. | #19 (0.05), #10 (0.02), #6 (-0.02) | Pass |
| 11 | Out-of-dataset | What is the hostel fee for international students? | Fallback: "I could not find this information in the provided dataset." | I could not find this information in the provided dataset. | #6 (0.77), #8 (0.53), #5 (0.50) | Pass |
| 12 | Out-of-dataset | Who is the principal of the college? | Fallback: "I could not find this information in the provided dataset." | I could not find this information in the provided dataset. | #12 (0.43), #13 (0.41), #21 (0.39) | Pass |

**Result: 12/12 passed.**
