from collections import Counter
import jieba


def stopwordslist(filepath):
    stopwords = [line.strip() for line in open ('D://PycharmProjects/TextDataMiningandPythonApplication/stopwords.txt', 'r').readlines()]
    return stopwords


def seg_sentence(sentence):
    sentence_seged = jieba.cut(sentence.strip())
    stopwords = stopwordslist('D://PycharmProjects/TextDataMiningandPythonApplication/stopwords.txt')
    outstr = ''
    for word in sentence_seged:
        if word not in stopwords:
            if word != '\t':
                outstr += word
                outstr += ' '
    return outstr


with open('D://PycharmProjects/TextDataMiningandPythonApplication/test3125.txt', 'r',  encoding='utf-8') as f:
    for line in f:
        line_seg = seg_sentence(line)
        print(line_seg)
with open('D://PycharmProjects/TextDataMiningandPythonApplication/out3125.txt', 'r',  encoding='utf-8') as w:
    for word in line_seg:
        w.write(word)

