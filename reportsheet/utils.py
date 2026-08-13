# Author: Abraham Yusuf <bb6xt@yahoo.com>
# Date: 3/28/12
# Time: 11:59 PM

import os
from xlwt import Workbook, easyxf
from datetime import datetime
from business.models import *
from setup.models import *
from reportsheet.models import *
from sysadmin.models import *
from django.db.models import Max,Sum
from assessment.getordinal import *
import random

# from django.conf import settings
# from django.http import HttpResponse
# from django.template import Context
# from django.template.loader import get_template
# from django.utils.html import escape
# from xhtml2pdf import pisa






def term_range():

    today = datetime.now()
    tm = today.month

    if tm == 9 or tm == 10 or tm == 11 or tm == 12:
        terms=['First','Second','Third']


    if tm == 1 or tm == 2 or tm == 3 or tm == 4:
        terms=['Second','Third']


    if tm == 5 or tm == 6 or tm == 7 or tm == 8:
        terms=['Third']


    return terms


def current_term():

    today = datetime.now()

    tm = today.month

    if tm == 9 or tm == 10 or tm == 11 or tm == 12:
        term='First'

    if tm == 1 or tm == 2 or tm == 3 or tm == 4:
        term='Second'


    if tm == 5 or tm == 6 or tm == 7 or tm == 8:
        term='Third'

    return term


def matola(term,session,klass,arm,sublist,stuinfo):

    allsubsco = tblsubjectScores.objects.filter(academic_rec__in = stuinfo)

    stulist = [] 
    subavg = {}

    gavglist = []
    if term == 'Third':

        acaderec_third = stuinfo.filter(term = 'Third')

        for acaderec in acaderec_third:


            studenttt = acaderec.student
            stuinfo_session = stuinfo.filter(student=studenttt)

            da = 0
            db = 0
            dc = 0
            dd = 0
            de = 0
            df = 0

            
            c={}
            e={}
            anv={}
            ftp={}
            stp={}


            getdic = {}
            totscore = 0
            tosub = 0

            stgrade = ''


            for js in sublist:
                t= allsubsco.filter(academic_rec=acaderec,subject=js)
                if t.count() == 0:

                    u = {js:0}
                    u2 = {js:0}
                    ca = {js:0}
                    exam = {js:0}

                else:
                    totsubject = t.get()

                    ca2 = int(totsubject.mid_term_score)   + int(totsubject.endterm_data['scoreE_0'])
                    
                    u = {js:totsubject.term_score}
                    u2 = {js:totsubject.annual_avg}
                    ca={js:ca2}
                    exam={js:totsubject.endterm_data['scoreE_1']}




                    totscore += int(totsubject.term_score)
                    tosub += 1

                    g = totsubject.grade_endterm
                    if g[0] == 'A':
                        da += 1
                    elif g[0] == 'B':
                        db += 1
                    elif  g[0] == 'C':
                        dc += 1
                    elif g[0] == 'D':
                        dd += 1
                    elif  g[0] == 'E':
                       de += 1
                    else:
                        df +=1


                stgrade = str(da) +'A,'+str(db)+'B,'+str(dc)+'C,'+str(dd)+'D,'+str(de)+'E,'+str(df)+'F'

                getdic.update(u)
                c.update(ca)
                e.update(exam)
                anv.update(u2)

                acaderec_first = stuinfo_session.filter(term ='First')
                if acaderec_first.count() ==0:
                    first_termm = {js:0}

                else:
                    acaderec_first = acaderec_first.get()

                    fff = allsubsco.filter(academic_rec = acaderec_first,subject = js)
                    if fff.count()== 0:
                        first_termm = {js:0}
                    elif fff.count()== 1 :
                        fff=fff.get()
                        first_termm = {js:fff.term_score}



                ftp.update(first_termm)


                acaderec_second = stuinfo_session.filter(term = 'Second')
                if acaderec_second.count()==0:

                    second_termm = {js:0}

                else:
                    acaderec_second=acaderec_second.get()
                    ffp= allsubsco.filter(academic_rec = acaderec_second,subject = js)

                    if ffp.count() == 0:
                        second_termm = {js:0}
                    elif ffp.count() == 1:
                        ffp=ffp.get()
                        second_termm = {js:ffp.term_score}


                stp.update(second_termm)



            if tosub == 0:
                avgscore = 0
            else:
                avgscore = totscore/tosub


            stname = f"{acaderec.student.surname.title()} {acaderec.student.firstname.title()} {acaderec.student.othername.title()}"

                
            l ={'stname':stname,
                'admno':acaderec.student.admissionno,
                'grade':stgrade,
                'totalscore':totscore,
                'avgscore':avgscore,
                'end_term_score':getdic,
                'tca':c,
                'first_term':ftp,
                'second_term':stp,
                'annual':anv,
                'texam':e}


            stulist.append(l)


            ka = {avgscore:avgscore}
            subavg.update(ka)

            gavglist.append(avgscore)


        avglist = subavg.keys()
        # avglist.sort(reverse=True)
        avglist = sorted(subavg.keys(), reverse=True)
        n = 1
        #print 'old list',stuperc,'new list',flist
        finallist = []
        for d in avglist:
            pos = ordinal(n)
            for stl in stulist:
                if stl['avgscore'] == d:
                    jl = {'studentlist':stl,'pos':pos}
                    finallist.append(jl)
            j = gavglist.count(d)
            n += j
        return finallist


    elif term == 'Second':
        stuinfo = Student.objects.filter(admitted_session = session,
            admitted_class = klass,
            gone = False,
            second_term=1,
            admitted_arm=arm)

        for j in stuinfo:
            acaderec = StudentAcademicRecord.objects.filter(student = j,
                session = session,
                term = term)

            acaderec_first = StudentAcademicRecord.objects.filter(student = j,
                session = session,
                term = 'First')

            acaderec_first_count = acaderec_first.count()


            da = 0
            db = 0
            dc = 0
            dd = 0
            de = 0
            df = 0


            getdic = {} #end term score
            c={}
            e={}
            ftp={}
            sub_avv={}

            totscore = 0
            tosub = 0 #total subject offered by a student
            
            stgrade = ''

            for js in sublist: #subject list

                tottt = SubjectScore.objects.filter(academic_rec = acaderec,klass = klass,session = session,subject = js)
                if tottt.count() == 0:

                    u = {js:0}
                    ca = {js:0}
                    exam = {js:0}

                else:
                    totsubject = tottt.get()
                    ca2 = int(totsubject.third_ca) + int(totsubject.fourth_ca)


                    ca={js:ca2}
                    exam={js:totsubject.sixth_ca}                    
                    u = {js:totsubject.end_term_score}

                    totscore += int(totsubject.end_term_score)
                    tosub += 1

                    g = totsubject.grade
                    if g[0] == 'A':
                        da += 1
                    elif g[0] == 'B':
                        db += 1
                    elif  g[0] == 'C':
                        dc += 1
                    elif g[0] == 'D':
                        dd += 1
                    elif  g[0] == 'E':
                       de += 1
                    else:
                        df +=1


                stgrade = str(da) +'A,'+str(db)+'B,'+str(dc)+'C,'+str(dd)+'D,'+str(de)+'E,'+str(df)+'F'



                getdic.update(u)
                c.update(ca)
                e.update(exam)

                if acaderec_first_count==0:
                    first_termm = {js:0}
                else:
                    try:
                        fff = SubjectScore.objects.get(academic_rec = acaderec_first ,klass = klass,session = session,subject = js)
                        first_termm = {js:fff.end_term_score}
                    except:
                        first_termm = {js:0}

                ftp.update(first_termm)

                if acaderec_first_count==0:
                    if tottt.count()==0:
                        sub_avg=0
                    else:
                        sub_avg = totsubject.end_term_score

                else:
                    sub_avg = (int(fff.end_term_score) + int(totsubject.end_term_score ))*0.5 



                aa = {js:sub_avg}
                
                sub_avv.update(aa)



            if tosub == 0:
                avgscore = 0
            else:
                avgscore = totscore/tosub



            l ={'stname':j.fullname,
                'admno':j.admissionno,
                'totalscore':totscore,
                'avgscore':avgscore,
                'grade':stgrade,
                'averages':sub_avv,
                'end_term_score':getdic,
                'tca':c,
                'first_term':ftp,
                'texam':e}

            stulist.append(l)

            ka = {avgscore:avgscore}
            subavg.update(ka)

            gavglist.append(avgscore)

        avglist = subavg.keys()
        avglist.sort(reverse=True)
        n = 1
        #print 'old list',stuperc,'new list',flist
        finallist = []
        for d in avglist:
            pos = ordinal(n)
            for stl in stulist:
                if stl['avgscore'] == d:
                    jl = {'studentlist':stl,'pos':pos}
                    finallist.append(jl)
            j = gavglist.count(d)
            n += j
        return finallist


    elif term == 'First':
        stuinfo = Student.objects.filter(admitted_session = session,
            admitted_class = klass,
            gone = False,
            first_term=1,
            admitted_arm=arm)

        for j in stuinfo:
            acaderec = StudentAcademicRecord.objects.filter(student = j,
                session = session,
                term = term)

            getdic = {} #end term score
            c={}
            e={}

            totscore = 0
            tosub = 0 #total subject offered by a student
            
            for js in sublist:


                if SubjectScore.objects.filter(academic_rec = acaderec,klass = klass,session = session,subject = js).count() == 0:
                    u = {js:0}
                    ca = {js:0}
                    exam = {js:0}

                else:
                    totsubject = SubjectScore.objects.get(academic_rec = acaderec,
                        klass = klass,
                        session = session,
                        subject = js)

                    ca2 = int(totsubject.third_ca) + int(totsubject.fourth_ca)


                    ca={js:ca2}
                    exam={js:totsubject.sixth_ca}                    
                    u = {js:totsubject.end_term_score}

                    totscore += int(totsubject.end_term_score)
                    tosub += 1

                getdic.update(u)
                c.update(ca)
                e.update(exam)


            if tosub == 0:
                avgscore = 0
            else:
                avgscore = totscore/tosub


            l ={'stname':j.fullname,
                'admno':j.admissionno,
                'totalscore':totscore,
                'avgscore':avgscore,
                'end_term_score':getdic,
                'tca':c,
                'texam':e}

            stulist.append(l)

            ka = {avgscore:avgscore}
            subavg.update(ka)

            gavglist.append(avgscore)

        avglist = subavg.keys()
        avglist.sort(reverse=True)
        n = 1
        #print 'old list',stuperc,'new list',flist
        finallist = []
        for d in avglist:
            pos = ordinal(n)
            for stl in stulist:
                if stl['avgscore'] == d:
                    jl = {'studentlist':stl,'pos':pos}
                    finallist.append(jl)
            j = gavglist.count(d)
            n += j


        return finallist




def bsheetforsa(term,session,klass,arm,sublist,stuinfo):
    allsubsco = tblsubjectScores.objects.filter(academic_rec__in = stuinfo)
    stulist = []
    subavg = {} #subject average

    gavglist = []
    if term == 'Third':
        acaderec_third = stuinfo.filter(term = 'Third')
        for acaderec in acaderec_third:

            studenttt = acaderec.student
            stuinfo_session = stuinfo.filter(student=studenttt)
        
            da = 0
            db = 0
            dc = 0
            dd = 0
            de = 0
            df = 0

            c={} #ca
            e={} #exam score only
            anv={} #annual average
            ftp={} #first term
            scnd={} #second term
            

            getdic = {}
            totscore = 0
            tosub = 0

            stgrade = ''


            for js in sublist:
                t= allsubsco.filter(academic_rec=acaderec,subject=js)
                if t.count() == 0:

                    u = {js:0}
                    u2 = {js:0}
                    ca = {js:0}
                    exam = {js:0}

                else:
                    totsubject = t.get()

                    ca2 = int(totsubject.mid_term_score)   + int(totsubject.endterm_data['scoreE_0'])
                    
                    u = {js:totsubject.term_score}
                    u2 = {js:totsubject.annual_avg}
                    ca={js:ca2}
                    exam={js:totsubject.endterm_data['scoreE_1']}

                    totscore += int(totsubject.term_score)
                    tosub += 1

                    g = totsubject.grade_endterm
                    if g[0] == 'A':
                        da += 1
                    elif g[0] == 'B':
                        db += 1
                    elif  g[0] == 'C':
                        dc += 1
                    elif g[0] == 'D':
                        dd += 1
                    elif  g[0] == 'E':
                       de += 1
                    else:
                        df +=1


                stgrade = str(da) +'A,'+str(db)+'B,'+str(dc)+'C,'+str(dd)+'D,'+str(de)+'E,'+str(df)+'F'
                
                getdic.update(u)
                c.update(ca)
                e.update(exam)
                anv.update(u2) #annual avg



                acaderec_first = stuinfo_session.filter(term ='First')
                if acaderec_first.count() ==0:
                    first_termm = {js:0}

                else:
                    acaderec_first = acaderec_first.get()

                    fff = allsubsco.filter(academic_rec = acaderec_first,subject = js)
                    if fff.count()== 0:
                        first_termm = {js:0}
                    elif fff.count()== 1 :
                        fff=fff.get()
                        first_termm = {js:fff.term_score}



                ftp.update(first_termm)


                acaderec_second = stuinfo_session.filter(term = 'Second')
                if acaderec_second.count()==0:

                    second_termm = {js:0}

                else:
                    acaderec_second=acaderec_second.get()
                    ffp= allsubsco.filter(academic_rec = acaderec_second,subject = js)

                    if ffp.count() == 0:
                        second_termm = {js:0}
                    elif ffp.count() == 1:
                        ffp=ffp.get()
                        second_termm = {js:ffp.term_score}


                scnd.update(second_termm)


            if tosub == 0:
                avgscore = 0
            else:
                avgscore = totscore/tosub


            stname = f"{acaderec.student.surname.title()} {acaderec.student.firstname.title()} {acaderec.student.othername.title()}"


            l ={'stname':stname,
                'admno':acaderec.student.admissionno,
                'grade':stgrade,

                'totalscore':totscore,
                'avgscore':avgscore,

                'end_term_score':getdic,
                'tca':c,
                'first_term':ftp,
                'second_term':scnd,
                'annual':anv,                
                'texam':e}
                

            stulist.append(l)



            ka = {avgscore:avgscore}
            subavg.update(ka)
            gavglist.append(avgscore)

        avglist = subavg.keys()
        # avglist.sort(reverse=True)
        avglist = sorted(subavg.keys(), reverse=True)
        n = 1
        #print 'old list',stuperc,'new list',flist
        finallist = []
        for d in avglist:
            pos = ordinal(n)
            for stl in stulist:
                if stl['avgscore'] == d:
                    jl = {'studentlist':stl,'pos':pos}
                    finallist.append(jl)
            j = gavglist.count(d)
            n += j
        return finallist
        

    elif term == 'Second':
        stuinfo = Student.objects.filter(admitted_session = session,
            admitted_class = klass,
            gone = False,
            second_term=1,
            admitted_arm=arm)

        for j in stuinfo:
            acaderec = StudentAcademicRecord.objects.filter(student = j,
                session = session,
                term = term)

            acaderec_first = StudentAcademicRecord.objects.filter(student = j,
                session = session,
                term = 'First')

            acaderec_first_count = acaderec_first.count()


            da = 0
            db = 0
            dc = 0
            dd = 0
            de = 0
            df = 0


            getdic = {} #end term score
            c={}
            e={}
            ftp={}
            sub_avv={}

            totscore = 0
            tosub = 0 #total subject offered by a student
            
            stgrade = ''

            for js in sublist: #subject list

                tottt = SubjectScore.objects.filter(academic_rec = acaderec,klass = klass,session = session,subject = js)
                if tottt.count() == 0:

                    u = {js:0}
                    ca = {js:0}
                    exam = {js:0}

                else:
                    totsubject = tottt.get()
                    ca2 = int(totsubject.third_ca) + int(totsubject.fourth_ca)


                    ca={js:ca2}
                    exam={js:totsubject.sixth_ca}                    
                    u = {js:totsubject.end_term_score}

                    totscore += int(totsubject.end_term_score)
                    tosub += 1

                    g = totsubject.grade
                    if g[0] == 'A':
                        da += 1
                    elif g[0] == 'B':
                        db += 1
                    elif  g[0] == 'C':
                        dc += 1
                    elif g[0] == 'D':
                        dd += 1
                    elif  g[0] == 'E':
                       de += 1
                    else:
                        df +=1


                stgrade = str(da) +'A,'+str(db)+'B,'+str(dc)+'C,'+str(dd)+'D,'+str(de)+'E,'+str(df)+'F'



                getdic.update(u)
                c.update(ca)
                e.update(exam)

                if acaderec_first_count==0:
                    first_termm = {js:0}
                else:
                    try:
                        fff = SubjectScore.objects.get(academic_rec = acaderec_first ,klass = klass,session = session,subject = js)
                        first_termm = {js:fff.end_term_score}
                    except:
                        first_termm = {js:0}

                ftp.update(first_termm)

                if acaderec_first_count==0:
                    if tottt.count()==0:
                        sub_avg=0
                    else:
                        sub_avg = totsubject.end_term_score

                else:
                    sub_avg = (int(fff.end_term_score) + int(totsubject.end_term_score ))*0.5 



                aa = {js:sub_avg}
                
                sub_avv.update(aa)



            if tosub == 0:
                avgscore = 0
            else:
                avgscore = totscore/tosub



            l ={'stname':j.fullname,
                'admno':j.admissionno,
                'totalscore':totscore,
                'avgscore':avgscore,
                'grade':stgrade,
                'averages':sub_avv,
                'end_term_score':getdic,
                'tca':c,
                'first_term':ftp,
                'texam':e}

            stulist.append(l)

            ka = {avgscore:avgscore}
            subavg.update(ka)

            gavglist.append(avgscore)

        avglist = subavg.keys()
        avglist.sort(reverse=True)
        n = 1
        #print 'old list',stuperc,'new list',flist
        finallist = []
        for d in avglist:
            pos = ordinal(n)
            for stl in stulist:
                if stl['avgscore'] == d:
                    jl = {'studentlist':stl,'pos':pos}
                    finallist.append(jl)
            j = gavglist.count(d)
            n += j
        return finallist





def getbusiness_section(branch,klass):

    stre = tblbusinessstream.objects.get(branch=branch,stream_alias = klass)
    section=stre.section.section.section
    psec =tblplatformsections.objects.get(section=section)
    bsec=tblbusinesssections.objects.get(branch=branch,section=psec)


    subsection=stre.subsection.subsection.subsection
    psubsec =tblplatformsubsections.objects.get(subsection=subsection)
    bsubsec=tblbusinesssubsections.objects.get(branch=branch,subsection=psubsec)


    user_details={'bsec':bsec, 'bsubsec':bsubsec,'psec':psec,'psubsec':psubsec,'bstr':stre}


    return user_details


def first_term_results(branch,bsec,bsubsec,rec, wef):
    e=0

def mid_term_stats(branch,bsec,bsubsec,rec, wef):


        maxx_score= sum(int(value) for key , value in rec.midterm_data.items() if key.startswith("maxscoreM_") and str(value).isdigit())

        total_score= sum(int(value) for key , value in rec.midterm_data.items() if key.startswith("scoreM_") and str(value).isdigit())


        if rec.midterm_data['scoreM_0'] > '0':
            mid = int(total_score) * int(wef) / int(maxx_score)
            mid = round(mid,1)
            rec.mid_term_score=mid
            rec.save()


            mid_term_score_100 = int(total_score) * 100 / int(maxx_score)
            mid_term_score_100 = round(mid_term_score_100,1)

        else:

            mid_term_score_100 = float(rec.mid_term_score) * 100 / int(wef)
            mid_term_score_100 = round(mid_term_score_100,1)

        #grade , remarks, your mid scores_made up to 100
        s= tblcognitivegrade.objects.get(branch=branch, section=bsec,subsection=bsubsec,
            start__lte = mid_term_score_100,end__gte  = mid_term_score_100)

        rec.grade_midterm=s.grade
        rec.remarks_mid=s.remark
        rec.mid_score_100 = mid_term_score_100
        rec.save()


        return 'ok'



def end_term_stats(branch,bsec,bsubsec,rec, wef):



        maxx_scoreE= sum(int(value) for key , value in rec.endterm_data.items() if key.startswith("maxscoreE_") and str(value).isdigit())

        total_scoreE= sum(int(value) for key , value in rec.endterm_data.items() if key.startswith("scoreE_") and str(value).isdigit())

        endterm = int(total_scoreE) * int(wef) / int(maxx_scoreE)

        endterm=round(endterm,1)

        rec.end_term_score=endterm

        rec.save()





        rec.term_score= float(rec.mid_term_score) + float(rec.end_term_score) #term_score calculation
        rec.save()

        # grade, remark term score
        s= tblcognitivegrade.objects.get(branch=branch, section=bsec,subsection=bsubsec,
            start__lte = rec.term_score,end__gte  = rec.term_score)

        rec.grade_endterm=s.grade
        rec.remarks_end=s.remark
        rec.save()


        return 'ok'





def endtermstarts(branch, session,term,klass,arm):

    casum=0
    totsub=0
    midsum=0
    totalmark2=0

    subject_count=0
    end_sum =0

    bsec=getbusiness_section(branch,klass)


    stream = tblStudentAcademicRecord.objects.filter(branch=branch, admitted_session=session,
        term= term,
        admitted_class=klass,
        gone=False)


    classroom=stream.filter(admitted_arm=arm)

    mysubjects = tblsubjectScores.objects.filter(academic_rec__in = classroom,term_score__gt=5)

    for acaderec in classroom:
        mysub = mysubjects.filter(academic_rec = acaderec)
        totsub= mysub.count()

        if totsub==0:
            totalmark2=0
            student_average=0
            student_average2=0
        else:


            totalmark = mysub.aggregate(Sum('term_score'))
            totalmark2 = totalmark['term_score__sum']

            student_average= totalmark2 / int(totsub)

            student_average2=int(student_average)

        acaderec.stu_ave_end=student_average


        s= tblcognitivegrade.objects.get(branch=branch, section=bsec['bsec'],subsection=bsec['bsubsec'],
            start__lte = student_average2,end__gte  = student_average2)

        acaderec.grade_end=s.grade ## 1. student overall grade

        acaderec.save() ## 2. student averages

        subject_count=subject_count+totsub
        end_sum=end_sum + totalmark2

    try:
        class_Average = end_sum / int(subject_count)## 3. Classroom averages
    except:
        class_Average = 0

    classroom.update(class_ave_end=class_Average)

    stuperc = []

    for k in classroom: ## 4. classroomposition
        stuperc.append(k.stu_ave_end)
    stuperc.sort(reverse=True)

    n = 1
    for d in stuperc:
        pos = ordinal(n)
        classroom.filter(stu_ave_end=d).update(position_klass=pos)
        j = stuperc.count(d)
        n += j

    stuperc = [] #resetting stuperc
    for k in stream : ## 5. streamposition
        stuperc.append(k.stu_ave_end)
    stuperc.sort(reverse=True)

    n = 1
    for d in stuperc:
        pos = ordinal(n)
        stream.filter(stu_ave_end=d).update(position_stream=pos)
        j = stuperc.count(d)
        n += j


    dept = [k.subclass for k in classroom ]
    new_list=[]

    [new_list.append(item) for item in dept if item not in new_list] #remove repeatition from list


    # return new_list

    dsec = tblplatformsubjectdept.objects.get(dept = new_list[0], section= bsec['psec'],
            subsection=bsec['psubsec']) ## 6. Subject averages


    df = tblbusinesssubjectdept.objects.get(branch=branch, section=bsec['bsec'], subsection=bsec['bsubsec'],
        department = dsec )

    sublist = tblbusinesssubject.objects.filter(branch=branch, section=bsec['bsec'], subsection=bsec['bsubsec'],
        department = df )

    ppp=0
    varrid=0

    for s in sublist:
        subject = s.subject

        subjectcount = mysubjects.filter( subject = subject)

        totstudent=subjectcount.count()

        ppp=totstudent+ppp

        totsubject = subjectcount.aggregate(Sum('term_score'))
        vv = totsubject['term_score__sum']


        if vv is None :
            subject_avg=0.0
        else:
            if ppp == 0:
                subject_avg=0.0
            else:
                varrid=vv+varrid
                subject_avg = varrid / ppp

        subjectcount.update(subject_avg_end = subject_avg)

        varrid=0 #initialie values
        ppp=0 #initialie values


        # return subjectcount

        stusubp = [] ## 7.   subjectposition
        for h in subjectcount:
            stusubp.append(h.term_score)
        stusubp.sort(reverse=True)

        b = 1
        for t in stusubp:
            spos = ordinal(b)
            subjectcount.filter(term_score = t).update(subject_position_end = spos)
            f = stusubp.count(t)
            b += f



    return 'ok'


def Unique_subjects(subsco):
    my_subject = []
    for s in subsco:
        subject = s.subject
        if subject not in my_subject:
            my_subject.append(subject)

    return my_subject




def THIRD_TERM_RESULTS(user,bsec,next_term,getgrading,allstuinfo,stuinfo_term,allsubsco,allaffective,allpsycho,session):


    replist=[]


    ssu =0
    ssa=0
    ssp=0


    
    for g in next_term: ## Times school opened*********
        ssu = ssu+ int(g.duration)

    class_scores = 0
    allkt = 0
    sum_of_subject_averages=0
    sum_of_subject_averages_class=0
    subject_total=0




    for acaderec in stuinfo_term:
        klass = acaderec.admitted_class
        affective=allaffective.get(academic_rec=acaderec)
        affective_data =affective.affective_data

        psycho= allpsycho.get(academic_rec=acaderec)
        psycho_data = psycho.psycho_data

        subsco = allsubsco.filter(academic_rec = acaderec)
        rtotals= subsco.aggregate(Sum('term_score'))
        rtotals = rtotals['term_score__sum']



        studenttt = acaderec.student
        stuinfo_session = allstuinfo.filter(student=studenttt)




        attendance = stuinfo_session.aggregate(ssa = Sum('days_absent'), ssp=Sum('days_present'))

        ssa=attendance['ssa']
        ssp=attendance['ssp']




        #****OBTAINING FIRST TERM RECORDS *******************
        acaderec_first=stuinfo_session.filter(student=studenttt, term='First')

        if acaderec_first.count() >0:
            acaderec1=acaderec_first.get()
            rtotalsec1 = allsubsco.filter(academic_rec=acaderec1)
            rtotalsec1 =rtotalsec1.aggregate(Sum('term_score'))
            # rtotalsec1 = int(rtotalsec1['term_score__sum'])
        else:
            rtotalsec1 = 0


        #*******#OBTAINING SECOND TERM RECORDS *******************
        acaderec_second=stuinfo_session.filter(student=studenttt,term='Second')

        if acaderec_second.count() >0:
            acaderec2=acaderec_second.get()
            rtotalsec2 = allsubsco.filter(academic_rec=acaderec1)
            rtotalsec2 =rtotalsec2.aggregate(Sum('term_score'))
            # rtotalsec2 = int(rtotalsec2['term_score__sum'])
        else:
            rtotalsec2 = 0



        subscoo = allsubsco.filter(academic_rec__in = stuinfo_session )



        t2t=Unique_subjects(subscoo)



        perf=[]
        kt= 0
        tottal_scores = 0

        allfirst=0
        allsecond=0
        allthird =0


        for subject in t2t:
            if acaderec_first.count()==1:
                acaderec1=acaderec_first.get()
                p1= subscoo.filter(academic_rec = acaderec1,subject=subject)
                if p1.count()==1:
                    p1=p1.get()
                    pf=p1.term_score
                    if pf =='0':
                        kt =kt +0
                    else:
                        kt =kt +1
                    tottal_scores= tottal_scores+ int(pf)
                    allfirst= allfirst + int(pf)
                else:
                    pf='N/A'
            else:
                pf ='N/A'



            if acaderec_second.count() ==1:
                acaderec2=acaderec_second.get()
                p2= subscoo.filter(academic_rec = acaderec2,subject=subject)
                if p2.count()==1:
                    p2=p2.get()
                    ps=p2.term_score
                    if ps == '0':
                        kt =kt +0
                    else:
                        kt = kt + 1

                    tottal_scores= tottal_scores+ int(ps)
                    allsecond=allsecond + int(ps)
                else:
                    ps='N/A'
            else:
                ps='N/A'



            p3= subscoo.filter(academic_rec = acaderec,subject=subject)
            if p3.count()==1:
                p3=p3.get()
                pt=p3.term_score
                if pt == '0':
                    kt =kt +0
                else:
                    kt =kt +1
                tottal_scores= tottal_scores+ int(pt)
                allthird =allthird + int(pt)

            else:
                pt='N/A'


            if kt==0:
                ave=  0
            elif kt > 0:
                ave=  round((tottal_scores / kt),2)

            subscoo.filter(academic_rec = acaderec,subject=subject).update(annual_avg=ave)


            ave_int = int(ave)


            st_grade = tblcognitivegrade.objects.get(branch=user['branch'],section=bsec['bsec'],
                    subsection=bsec['bsubsec'],  start__lte = ave_int,  end__gte = ave_int)


            d= {'subject':subject,
                    'first':pf,
                    'second':ps,
                    'third':pt,
                    'annual':ave,
                    'annual_grade':st_grade.grade,
                    'annual_grade_remark':st_grade.remark}

            perf.append(d)

            sum_of_subject_averages = round((sum_of_subject_averages + ave),2)

            sum_of_subject_averages_class=sum_of_subject_averages_class + ave

            class_scores = class_scores+ tottal_scores
            allkt =allkt + kt
            tottal_scores = 0
            kt = 0

        annual_class_avg = round((class_scores / allkt),2)

        an_sc = allfirst + allsecond + allthird


        an_avg= sum_of_subject_averages / len(t2t)
        an_avg = round(an_avg,2)

        an_avg_int=int(an_avg)




        subject_total = subject_total + len(t2t)


        an_grade =  tblcognitivegrade.objects.get(branch=user['branch'],  section=bsec['bsec'],
                subsection=bsec['bsubsec'],   start__lte = an_avg_int,
                end__gte = an_avg_int)



        category = klass[0:2]
        ggg=klass[-1]

        
        coma= tblcom.objects.filter(branch=user['branch'],
            subsection=bsec['bsubsec'],
            startt__lte = an_avg_int, 
            stopp__gte  =an_avg_int)


        idvar=[]
        for h in coma:
            idvar.append(h.id)
        
        uid=0
        uid = random.choice(idvar)
        esther=coma.get(id=uid)



        if ggg == '1':
            nxt = category + " " + '2'
        elif ggg == '2':
            nxt = category + " " + '3'
        else:
            nxt = 'SS 1'



        if an_grade.grade=='F':
            comment = esther.comment + ' Advice to repeat'
        else:
            comment=esther.comment + ' Promoted to ' + nxt



        annualrec = tblStudentAnnualRecord.objects.filter(branch=user['branch'],annual_acaderec =acaderec ,session =session)
        
        if annualrec.count() == 0:
            tblStudentAnnualRecord(branch=user['branch'],annual_acaderec =acaderec ,session =session, stu_ave_annual = an_avg,
                class_ave_annual = annual_class_avg, grade_annual = an_grade.grade, annual_comment=comment).save()
        else:
            annualrec.update(stu_ave_annual = an_avg,class_ave_annual = annual_class_avg, grade_annual = an_grade.grade, annual_comment=comment)



        cummulative={'total':perf,  'total_score':tottal_scores,
                       'days_open':ssu,
                        'days_absent':ssa,
                        'days_present':ssp,
                        'totalfirst':allfirst,
                        'totalsecond':allsecond,
                        'totalthird':allthird,
                        'cummulative_comment':comment,
                        'total_subject_avg':sum_of_subject_averages,
                        'an_avg':an_avg,
                        'annual_class_avg':annual_class_avg,
                        'an_grade':an_grade.grade}





        #**********************************************
        summary = {'studentinfo':acaderec,
                    'academic':subsco,
                    'affective':affective_data,
                    'sycho':psycho_data,
                    'subject':subsco,
                    'totalmark':rtotals,
                    'totalmark1':rtotalsec1,
                    'totalmark2':rtotalsec2,
                    'getgrading':getgrading}




        k = {'summary':summary,'cummulative':cummulative}
        replist.append(k)





        an_avg=0
        sum_of_subject_averages= 0



    overall_class_avg = sum_of_subject_averages_class / subject_total


    return replist






def ANNUAL_STATS_ORI(user,bsec,allstuinfo,stuinfo_term,allsubsco):


    replist=[]

    class_scores = 0
    allkt = 0
    sum_of_subject_averages=0
    sum_of_subject_averages_class=0
    subject_total=0




    for acaderec in stuinfo_term:
        klass = acaderec.admitted_class


        subsco = allsubsco.filter(academic_rec = acaderec)
        rtotals= subsco.aggregate(Sum('term_score'))
        rtotals = rtotals['term_score__sum']



        studenttt = acaderec.student.id
        stuinfo_session = allstuinfo.filter(student=studenttt)




        #****OBTAINING FIRST TERM RECORDS *******************
        acaderec_first=stuinfo_session.filter(student=studenttt, term='First')

        if acaderec_first.count() >0:
            acaderec1=acaderec_first.get()
            rtotalsec1 = allsubsco.filter(academic_rec=acaderec1)
            rtotalsec1 =rtotalsec1.aggregate(Sum('term_score'))
            # rtotalsec1 = int(rtotalsec1['term_score__sum'])
        else:
            rtotalsec1 = 0


        #*******#OBTAINING SECOND TERM RECORDS *******************
        acaderec_second=stuinfo_session.filter(student=studenttt,term='Second')

        if acaderec_second.count() >0:
            acaderec2=acaderec_second.get()
            rtotalsec2 = allsubsco.filter(academic_rec=acaderec1)
            rtotalsec2 =rtotalsec2.aggregate(Sum('term_score'))
            # rtotalsec2 = int(rtotalsec2['term_score__sum'])
        else:
            rtotalsec2 = 0



        subscoo = allsubsco.filter(academic_rec__in = stuinfo_session )



        t2t=Unique_subjects(subscoo)



        perf=[]
        kt= 0
        tottal_scores = 0

        allfirst=0
        allsecond=0
        allthird =0


        for subject in t2t:
            if acaderec_first.count()==1:
                acaderec1=acaderec_first.get()
                p1= subscoo.filter(academic_rec = acaderec1,subject=subject)
                if p1.count()==1:
                    p1=p1.get()
                    pf=p1.term_score
                    if pf =='0':
                        kt =kt +0
                    else:
                        kt =kt +1
                    tottal_scores= tottal_scores+ int(pf)
                    allfirst= allfirst + int(pf)
                else:
                    pf='N/A'
            else:
                pf ='N/A'



            if acaderec_second.count() ==1:
                acaderec2=acaderec_second.get()
                p2= subscoo.filter(academic_rec = acaderec2,subject=subject)
                if p2.count()==1:
                    p2=p2.get()
                    ps=p2.term_score
                    if ps == '0':
                        kt =kt +0
                    else:
                        kt = kt + 1

                    tottal_scores= tottal_scores+ int(ps)
                    allsecond=allsecond + int(ps)
                else:
                    ps='N/A'
            else:
                ps='N/A'



            p3= subscoo.filter(academic_rec = acaderec,subject=subject)
            if p3.count()==1:
                p3=p3.get()
                pt=p3.term_score
                if pt == '0':
                    kt =kt +0
                else:
                    kt =kt +1
                tottal_scores= tottal_scores+ int(pt)
                allthird =allthird + int(pt)

            else:
                pt='N/A'


            if kt==0:
                ave=  0
            elif kt > 0:
                ave=  round((tottal_scores / kt),2)

            subscoo.filter(academic_rec = acaderec,subject=subject).update(annual_avg=ave)


            ave_int = int(ave)


            st_grade = tblcognitivegrade.objects.get(branch=user['branch'],section=bsec['bsec'],
                    subsection=bsec['bsubsec'],  start__lte = ave_int,  end__gte = ave_int)


            d= {'subject':subject,
                    'first':pf,
                    'second':ps,
                    'third':pt,
                    'annual':ave,
                    'annual_grade':st_grade.grade,
                    'annual_grade_remark':st_grade.remark}

            perf.append(d)

            sum_of_subject_averages = round((sum_of_subject_averages + ave),2)

            sum_of_subject_averages_class=sum_of_subject_averages_class + ave

            class_scores = class_scores+ tottal_scores
            allkt =allkt + kt
            tottal_scores = 0
            kt = 0

        annual_class_avg = round((class_scores / allkt),2)

        an_sc = allfirst + allsecond + allthird


        an_avg= sum_of_subject_averages / len(t2t)
        an_avg = round(an_avg,2)

        an_avg_int=int(an_avg)


        # try:
        #     ttt = StudentAnnualRecord.objects.get(student=j,klass=j.admitted_class,arm=j.admitted_arm,session=session)
        #     ttt.anualaverage=vvv
        #     ttt.save()
        # except:
        #     StudentAnnualRecord(student=j,klass=j.admitted_class,arm=j.admitted_arm,session=session,annualaverage=vvv).save()

        subject_total = subject_total + len(t2t)


        an_grade =  tblcognitivegrade.objects.get(branch=user['branch'],  section=bsec['bsec'],
                subsection=bsec['bsubsec'],   start__lte = an_avg_int,
                end__gte = an_avg_int)





        cummulative={'total':perf,  'total_score':tottal_scores,
                        'totalfirst':allfirst,
                        'totalsecond':allsecond,
                        'totalthird':allthird,
                        # 'cummulative_comment':comment,
                        'total_subject_avg':sum_of_subject_averages,
                        'an_avg':an_avg,
                        'annual_class_avg':annual_class_avg,
                        'an_grade':an_grade.grade}




        k = {'cummulative':cummulative}
        replist.append(k)





        an_avg=0
        sum_of_subject_averages= 0



    overall_class_avg = sum_of_subject_averages_class / subject_total


    return 'ok' #replist







def ANNUAL_STATS_1(user,bsec,allstuinfo,stuinfo_term,allsubsco):


    replist=[]

    class_scores = 0
    allkt = 0
    sum_of_subject_averages=0
    sum_of_subject_averages_class=0
    subject_total=0




    for acaderec in stuinfo_term:
        # klass = acaderec.admitted_class

        studenttt = acaderec.student#.id
        stuinfo_session = allstuinfo.filter(student=studenttt) #his 3 term presence

        allterms = [a.term for a in stuinfo_session]

        stu = tblStudentAnnualRecord.objects.filter(branch = user['branch'],session = user['sessions'], student = studenttt)
        
        if stu.count() == 0:
            stu = tblStudentAnnualRecord(branch = user['branch'],session = user['sessions'], student = studenttt).save()
        else:
            stu=stu.get()


        subscoo = allsubsco.filter(academic_rec__in = stuinfo_session )


        t2t=Unique_subjects(subscoo)



        perf=[]
        kt= 0
        tottal_scores = 0

        allfirst=0
        allsecond=0
        allthird =0

        for term in allterms:

            for subject in t2t:
                acaderec_term=stuinfo_session.filter(student=studenttt, term=term)
                if acaderec_term.count()==1:
                    acaderec1=acaderec_term.get()
                    p1= subscoo.filter(academic_rec = acaderec1,subject=subject)
                    if p1.count()==1:
                        p1=p1.get()
                        pf=p1.term_score
                        if pf ==0:
                            kt =kt +0
                        else:
                            kt =kt +1
                        tottal_scores= tottal_scores+ int(pf)
                        allfirst= allfirst + int(pf)
                    else:
                        pf=0
                else:
                    pf =0




                if kt==0:
                    ave=  0
                elif kt > 0:
                    ave=  round((tottal_scores / kt),2)

                subscoo.filter(academic_rec = acaderec,subject=subject).update(annual_avg=ave)


                ave_int = int(ave)


                st_grade = tblcognitivegrade.objects.get(branch=user['branch'],section=bsec['bsec'],
                        subsection=bsec['bsubsec'],  start__lte = ave_int,  end__gte = ave_int)


                sum_of_subject_averages = round((sum_of_subject_averages + ave),2)

                sum_of_subject_averages_class=sum_of_subject_averages_class + ave

                class_scores = class_scores+ tottal_scores
                allkt =allkt + kt
                tottal_scores = 0
                kt = 0



                annualsub= tblAnnualsubjectScores.objects.filter(branch=user['branch'],academic_rec=stu,subject=subject)
                if annualsub.count() == 0:

                    tblAnnualsubjectScores(branch=user['branch'],  academic_rec =stu,  subject = subject,
                        term =term, term_score = pf, grade =st_grade.grade, remarks =st_grade.remark, 
                        subject_avg_annual = ave_int, subject_position_annual = '1st',  subject_teacher ='Akim').save()
                else:
                    annualsub.update(subject = subject,term_score = pf, grade =st_grade.grade, remarks =st_grade.remark, 
                        subject_avg_annual = ave_int, subject_position_annual = '1st',  subject_teacher ='Akim')



        annual_class_avg = round((class_scores / allkt),2)

        an_sc = allfirst

        an_avg= sum_of_subject_averages / len(t2t)
        an_avg = round(an_avg,2)

        an_avg_int=int(an_avg)

        subject_total = subject_total + len(t2t)

        try:

            an_grade =  tblcognitivegrade.objects.get(branch=user['branch'],  section=bsec['bsec'],
                    subsection=bsec['bsubsec'],   start__lte = an_avg_int,
                    end__gte = an_avg_int)
        except:

            return an_avg_int



        an_avg=0
        sum_of_subject_averages= 0



        overall_class_avg = sum_of_subject_averages_class / subject_total


    return 'ok' #replist









def ANNUAL_STATS(user,bsec,allstuinfo,stuinfo_term,allsubsco,session):


    replist=[]

    class_scores = 0
    allkt = 0
    sum_of_subject_averages=0
    sum_of_subject_averages_class=0
    subject_total=0

    tblStudentAnnualRecord.objects.all().delete()
    tblAnnualsubjectScores.objects.all().delete()


    for acaderec in stuinfo_term:
        studenttt = acaderec.student#.id
        stuinfo_session = allstuinfo.filter(student=studenttt) #his 3 term presence

        allterms = [a.term for a in stuinfo_session]



        stup = tblStudentAnnualRecord.objects.filter(branch = user['branch'],session = session, student = studenttt)
        
        if stup.count() == 0:
            # stu = tblStudentAnnualRecord.objects.create(branch = user['branch'],session =session, student = studenttt).save()
            stu = tblStudentAnnualRecord(branch = user['branch'],session =session, student = studenttt)
            stu.save()
        
        elif stup.count() ==  1:
            stu=stup.get()
      

        subscoo = allsubsco.filter(academic_rec__in = stuinfo_session )
        t2t=Unique_subjects(subscoo)



        annualsub= tblAnnualsubjectScores.objects.filter(branch=user['branch']).select_related('academic_rec').filter(session=sessiom)


        subject_occurence_count =  0

        for term in allterms:

            for subject in t2t:
                acaderec_term=stuinfo_session.filter(student=studenttt, term=term)
                if acaderec_term.count()==1:
                    acaderec1=acaderec_term.get()
                    p1= subscoo.filter(academic_rec = acaderec1,subject=subject)
                    if p1.count()==1:
                        p1=p1.get()
                        term_score =p1.term_score
                        subject_occurence_count = cc + 1 
                    else:
                        term_score=0
                        subject_occurence_count = cc +  0
                else:
                    term_score =0
                    subject_occurence_count = cc +  0


        #         if kt==0:
        #             ave=  0
        #         elif kt > 0:
        #             ave=  round((tottal_scores / kt),2)

        #         subscoo.filter(academic_rec = acaderec,subject=subject).update(annual_avg=ave)


        #         ave_int = int(ave)


        #         st_grade = tblcognitivegrade.objects.get(branch=user['branch'],section=bsec['bsec'],
        #                 subsection=bsec['bsubsec'],  start__lte = ave_int,  end__gte = ave_int)


        #         sum_of_subject_averages = round((sum_of_subject_averages + ave),2)

        #         sum_of_subject_averages_class=sum_of_subject_averages_class + ave

        #         class_scores = class_scores+ tottal_scores
        #         allkt =allkt + kt
        #         tottal_scores = 0
        #         kt = 0




        # annual_class_avg = round((class_scores / allkt),2)

        # an_sc = allfirst

        # an_avg= sum_of_subject_averages / len(t2t)
        # an_avg = round(an_avg,2)

        # an_avg_int=int(an_avg)

        # subject_total = subject_total + len(t2t)

        # try:

        #     an_grade =  tblcognitivegrade.objects.get(branch=user['branch'],  section=bsec['bsec'],
        #             subsection=bsec['bsubsec'],   start__lte = an_avg_int,
        #             end__gte = an_avg_int)
        # except:

        #     return an_avg_int



        # an_avg=0
        # sum_of_subject_averages= 0



        # overall_class_avg = sum_of_subject_averages_class / subject_total


    return 'ok' #replist






