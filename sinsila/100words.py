letters = "abcdefghijklmnopqrstuvwxyz"

count = 0

for a in letters:
    for b in letters:
        for c in letters:
            for d in letters:
                for e in letters:
                    word = a + b + c + d + e
                    print(word)
                    count += 1
                    
                    if count == 100:
                        break
                if count == 100:
                    break
            if count == 100:
                break
        if count == 100:
            break
    if count == 100:
        break