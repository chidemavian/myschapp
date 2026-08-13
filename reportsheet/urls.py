from django.urls import path


from reportsheet.views import *


urlpatterns = [
    path('wel/', wel),

    path('enterca/', enterca),#Continueous Assessment for Secondary School
    path('getterm/', getterm),
    path('getclass/', getclass),
    path('getarmgrp/', getarmgroup),
    path('getsubject/', getsubject),
    path('getrep/', getrep),
    
    path('getstudent/', getallstudent),
    path('getsubjectscore1/', getsubjectscore1),
    path('editcas2both/<int:vid>/', editcas2bothtypespp),
    path('dataentryredirect/<int:vid>/', primary_url),


    path('subject_teacher_report/', subject_teacher_report),


    path('studentreport/', studentreportll),
    path('homeroomklass/', homeroomklass),
    path('getarmaff/', getarmaff),


    path('addsubject/', addsubject),
    path('getsubject4student/', getsubject4student),
    path('getmoresubject/', getmoresubject),


    path('ca_comments/', commentca),
    path('stucacom/', stucom),
    path('getstucommentca/', getcommentca),
    path('editcomment/<int:vid>/', editcomment),
    path('getstuprogress/', getprogress),

    path('psd/', psd),
    path('getstudentaff/', getstudentaff),

    path('getaffective/', getaffective),
    path('editaffective/<int:vid>/', editaffective),

    path('getpsyco/', getpsyco),
    path('editpsyco/<int:vid>/', editpsyco),

    path('reportsheet/', reportsheets),
    path('homeroomrpeport/', homeroomrpeport),



    
    # ####******************************PERFORMANCES*********************
    path('performance/selection/', selsubject),
    path('getstudentperf/', getstudentperf),


     path('getperformsubject/', pefsubject),
    path('performance/overall/', seloverall),
     path('getstudentoverallperf/', getstudentoverallperf),



    path('student/my_results/', my_results),





path('broadsheet/', broadsheet),








    path('principalcomment/', principalcomment),
    path('getstudentprinicipalcomment/', getstudentprincipalcomment),
    path('getprinicipalcomment/', getprincipalcomment),
    path('editcommentprin/<int:vid>/', editcommentprin),







































#     path('editcommentca1/<int:vid>/', editcommentca1),
#     path('getstudentacademic/', getstudentacademic1),

#     path('getstusubject/', getstusubject),

#     path('half_term/', halfterm),


#     path('student/my_subjects/', mysubjects),

#     path('student/my_subject_page/', mysubjectpage),

    
    
#     path('student/my_broadsheet/', my_broad_page),

#     # path('student/my_results_page/halfterm/', halfterm_student),

#     path('student/myassess/', myassess),
#     path('sn/class_notes/', stunotes),
#     path('sn/pq/', pq),
#     path('student/mybills/', mybills),
#     # path('lib/choose/', options),
#     path('student/printmybills/', printmybill),
#     path('student/mystudykit/', mystudykit),
#     path('student/mycomm/', mycomm),
#     path('student/ca_student/', castudent),

#     path('pupil/scripts/', my_scripts),

#     # path('student/allscripts/', allscripts),

#     path('class_list/', classlist),


#     path('getmycourse/', hgkvkuu),
#     path('stucourseform/', stucourseform),

#     path('getarm/', getarm),


#     path('getsubjectless/', getsubjectlesson),
#     path('getassign/', getassign),
#     path('editca/<int:vid>/', editca),


#     path('editcas/<int:vid>/', editcas),  #End term magana***************

#     path('editcas2/<int:vid>/', editcas2),   #mid term magana***************




#   # path('editcas2both/<int:vid>/', editcas2bothtypes),   #both CAs magana old sch*********


#     path('teacherrport/', teacher_report),
#     path('editcap/<int:vid>/', editcapry),
#     path('getsubjectscore/', getsubjectscore),

#     path('getsubjectscore2/', getsubjectscore2),
#     path('getsubjectscorep/', getsubjectscorep),



#     path('courseform/<int:vid>/', studentcourseform),
    
#     path('classlist/', getstudentlist),
#     path('getcomment/', getcomment),
#     path('comment/', getcomm),
#     path('getmycomment/', comment),
#     path('getstucomment/', getcomment),


#     path('getsubgroup/', changesubgrp),
#     path('editgrp/<int:vid>/', editsubgrp),




#     path('editcommentca2/<int:vid>/', editcommentca2),



#     path('getstudentsubject/', getstudentsubject),


#     path('getmorestudentsubject/', getmorestudentsubject),
#     path('addmoresubject/', addmoresubject),
#     path('deletemoresubject/', deletemoresubject),
#     path('confirmdeletemoresubject/<int:vid>/', confirmdeletemoresubject),
    
    
    
    


#     path('entercapry/', addsubject4pry),#Continueous Assessment for Primary School




#     path('getsubject4studentpry/', getsubject4studentpry),
#     path('getclassaffpry/', getclassaffpry),
    
#     path('reportopt/', reportopt),
#     path('indreport/', indreport),
#     path('mid-term-report/', reportsheetmidterm),
    
#     path('mid-term-broadsheet/', mid_term_broadsheet),
#     path('access-denied/', unautho),




#     # path('secondary_print_assessment/(\w+)/(\w+)/(\w+)/(\w+)/(\w+)/(\w+)/$', secondary_teacher_report),
#     path('secondary_print_assessment/<int:vid>/', secondary_teacher_report),
]


