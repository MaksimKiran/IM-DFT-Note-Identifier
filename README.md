# Abstract

This project was made for my Engineering Mathematics course, which is 
why it features a heavily annotated (in Macedonian) introduction to the 
functions and libraries used. Music and math are linked through a number 
of properties, one of them being frequency. In this project, frequency 
as a property of a sound wave is graphed, filtered and manipulated in 
order to obtain the 4 most important notes that make up a chord. The 
applications for this include real-time identification of notes while 
playing a chord which can be useful for facilitating learning music 
theory for any melodic instrument.

# Technical

A .wav file is read through scipy.io and is normalized. DFT is computed 
through the FFT algorithm within the numpy library. By adjusting the 
parameters of the find_peaks function in the signal library the 4 most 
important notes are identified, the ones with the highest frequency that 
pass the threshold. Graphs are plotted using matplotlib and a function 
is called to translate the frequencies to one of the 12 musical notes.
