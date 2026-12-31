const q=new URLSearchParams(location.search);window.EP=+(q.get('ep')||(await(await fetch('RENDER.json')).json().catch(()=>({ep:1}))).ep||1);await import(`./ep${window.EP}.js`);
