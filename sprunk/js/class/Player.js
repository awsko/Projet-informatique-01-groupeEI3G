class Player {
	constructor() {
		this.position = {
			x: 100,
			y: 100
		}
		this.velocity = {
			x:0,
			y:0,
		}


		this.width = 100
		this.height = 100
		this.sides = {
			bottom : this.position.y + this.height
		}
		this.gravity = 1
	}
	draw(){
	  c.fillStyle = 'red'
	  c.fillRect(this.position.x,this.position.y,this.width,this.height)


	}
	update(){
		// Déplacement horizontal
		this.position.x += this.velocity.x	
		// Déplacement vertical
		this.position.y += this.velocity.y
		// Application de la gravité
		this.velocity.y += this.gravity
		//Vérification du contact avec le sol
		if (this.position.y + this.height >= canvas.height) {
			this.position.y = canvas.height - this.height
			this.velocity.y = 0
		}
		// Mise à jour de la position des pieds
		this.sides.bottom = this.position.y + this.height
	}
	moveRight(){
		this.velocity.x = 5
	}
	moveLeft(){
		this.velocity.x = -5
	}
	stop(){
		this.velocity.x = 0
	}
	jump(){
		// si les pieds du perso touvhent le bas du canvas
		if (this.position.y + this.height >= canvas.height) {
			this.velocity.y = -15
		}
	}
}
