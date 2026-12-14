window.addEventListener('keydown', (event) =>{
	switch (event.key) {
	  case 'z':
	   if (player.velocity.y === 0) player.velocity.y = -20
	   break
	  case 'q':
	  	//déplace le joueur vers la gauche
	  	keys.q.pressed = true

	   break
	  case "d":
	  	//déplace le oueur vers la droite
	  	keys.d.pressed = true
	  	break
	}

})

window.addEventListener('keyup', (event) =>{
	switch (event.key) {
	  case 'q':
	  	//déplace le joueur vers la gauche
	  	keys.q.pressed = false

	   break
	  case "d":
	  	//déplace le oueur vers la droite
	  	keys.d.pressed = false
	  	break
	}

})