# A Python tool to analyze DNA sequences and translate codons
genetic_code={"ATG":"Met","CGT":"Arg","TGC":"Cys","GCA":"Ala","TAA":"Stop codon"}
bio_data=["ATGGCGAAG","ATGGCGTACCGTAA","GCAAAAAGTC","TGCGGTTTTA","ATGGCGTTC"]
def lab_receiver (*samples):
    index=0
    for sample in samples:
        print (f" the sample of patient {index+1} is {sample}")
        sample_length=len(sample)
        GC_content=((sample.count("G")+sample.count("C"))/sample_length*100)
        print(f" its GC content is : {GC_content:.2f} %")
        index +=1
        for i in range (0,len(sample)):
            codon=sample[i:i+3]
            if len(codon)==3:
                amino=genetic_code.get(codon,"unkown")
                print(f"{amino}", end="-")
                print("\n"+"="*20)
        if "AAAA" in sample:
            print("warning!")
            print("proteins", end="")
lab_receiver (*bio_data)
lab_receiver(*genetic_code)          

