from pypdf import  PdfWriter


def method(lis):

    merge = PdfWriter()

    for pdf in lis:
        merge.append(pdf)

    return merge.write("new.pdf")



lis = ["IGNOU Grade Card.pdf","machine-learning-roadmap-v2.pdf"]
method(lis)
