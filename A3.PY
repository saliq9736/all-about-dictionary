
student_data={"id1":{"name":"saliq","class":9,"subject_intergration":"english"
                     },"id2":{"name":"sami","class":10,"subject_intergration":"maths"} 
,"id3":{"name":"sana","class":11,"subject_intergration":"science"} 
,"id4":{"name":"hania","class":12,"subject_intergration":"history"} }
result={}
seen_keys=[]
for student_id,details in student_data.items():
    unique_key=details["subject_intergration"]
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id]=details
for k, v in result.items():
    print(k,":",v)
