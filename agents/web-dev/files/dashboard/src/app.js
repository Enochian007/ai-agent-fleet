(function(){var b=document.querySelectorAll('nav button'),s=document.querySelectorAll('main section');
function show(id){for(var i=0;i<s.length;i++){s[i].classList.toggle('on',s[i].id===id);b[i].classList.toggle('on',b[i].dataset.tab===id);}}
for(var i=0;i<b.length;i++){b[i].addEventListener('click',function(){show(this.dataset.tab);});}
if(b.length)show(b[0].dataset.tab);})();
