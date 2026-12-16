window.addEventListener('keydown', (event) =>{
	if (player.preventInput) return
	switch (event.key) {
	  case 'z':
	  	//ouvrir la porte
	  	for(let i = 0;i<doors.length; i++){
	  		const door = doors[i]
	  		if(player.hitbox.position.x + player.hitbox.width <=door.position.x+door.width &&
				player.hitbox.position.x >= door.position.x &&
				player.hitbox.position.y + player.hitbox.height >= door.position.y &&
				player.hitbox.position.y <= door.position.y + door.height)
	  		{
	  			player.velocity.x = 0
	  			player.velocity.y = 0 
	  			player.preventInput = true
	  			player.switchSprite('enterDoor')
	  			door.play()
	  			return


	  		}
	  	}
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