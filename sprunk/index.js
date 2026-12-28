const canvas = document.querySelector('canvas')
const c = canvas.getContext('2d')

canvas.width = 64*16 //1024
canvas.height = 64*9 //576

class Sprite {
	constructor({position, imageSrc}) {
		this.position = position
		this.image = new Image()
		this.image.src = imageSrc
	}
	draw(){
		c.drawImage(this.image,this.position.x,this.position.y)
	}
}


const backgroundLevel1 = new Sprite({
	position : {
		x:0, 
		y:0,
	},
	imageSrc : './img/backgroundLevel1.png'
})


const player = new Player()

let sensorDirection = "stop"

const keys= {
	w: {
		pressed: false
	},
	q : {
		pressed: false
	},
	d: {
		pressed: false
	},
}

function animate(){
	window.requestAnimationFrame(animate)

	backgroundLevel1.draw()

	if (sensorDirection === "right"){
		player.moveRight()
	} else if (sensorDirection === "left"){
		player.moveLeft()
	} else if (keys.d.pressed){
		player.moveRight()
	} else if (keys.q.pressed){
		player.moveLeft()
	} else {
		player.stop()
	}
	player.draw()
	player.update()	
}
animate()


