const canvas = document.querySelector('canvas')
const c = canvas.getContext('2d')

canvas.width = 64*16 //1024
canvas.height = 64*9 //576



const parsedCollisions = collisionLevel1.parse2D()
const collisionBlocks = parsedCollisions.createObjectsFrom2D()


const player = new Player({
	collisionBlocks,
	imageSrc: './img/king/idle.png',
	frameRate : 11,
	animations : {
		idleRight: {
			frameRate : 11,
			frameBuffer: 2,
			loop: true,
			imageSrc: './img/king/idle.png',

		},
		idleLeft: {
			frameRate : 11,
			frameBuffer: 2,
			loop: true,
			imageSrc: './img/king/idleLeft.png',
		},
		runRight: {
			frameRate : 8,
			frameBuffer: 4,
			loop: true,
			imageSrc: './img/king/runRight.png',
		},
		runLeft: {
			frameRate : 8,
			frameBuffer: 4,
			loop: true,
			imageSrc: './img/king/runLeft.png',
		},
		enterDoor: {
			frameRate : 8,
			frameBuffer: 4,
			loop: false,
			imageSrc: './img/king/enterDoor.png',
			onComplete: () => {
				console.log('complete')
				gsap.to(overlay,{
					opacity: 1,
				})
			}
		},
	}
})

// direction envoyée par le Grove Rotary Angle Sensor
let sensorDirection = "stop"

// connexion au serveur du Raspberry Pi
const socket = new WebSocket("ws://localhost:8001/ws")

// réception des commandes
socket.onmessage = (event) => {
    const data = JSON.parse(event.data)

    // Récupérer la direction du potentiomètre
    sensorDirection = data.direction

    // Déclencher le saut avec le Grove Button
    if (data.jump && !player.preventInput && player.velocity.y === 0) {
        player.velocity.y = -15
    }
}

// arrêt des commandes si la connexion est perdue
socket.onclose = () => {
    sensorDirection = "stop"
    console.log("Connexion aux capteurs fermée")
}

socket.onopen = () => {
    console.log("Connexion aux capteurs Grove réussie !")
}

socket.onerror = () => {
    console.log("Erreur de connexion aux capteurs")
}

const doors = [
	new Sprite({
		position: {
			x:767, 
			y:270,
		},
		imageSrc: './img/doorOpen.png',
		frameRate: 5,
		frameBuffer : 10,
		loop : false,
		autoplay: false,
	})
]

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

const overlay = {
	opacity: 0
}

function animate(){
	window.requestAnimationFrame(animate)

	backgroundLevel1.draw()
	collisionBlocks.forEach(collisionBlock =>{
		collisionBlock.draw()
	})

	doors.forEach(door =>{
		door.draw()
	})


	// combiner les commandes du clavier et du potentiomètre
const gameKeys = {
    ...keys,

    q: {
        pressed: sensorDirection === "left" || keys.q.pressed
    },

    d: {
        pressed: sensorDirection === "right" || keys.d.pressed
    }
}

// Gestion des déplacements et des animations
player.handleInput(gameKeys)

player.draw()
player.update()

	c.save()
	c.globalAlpha = overlay.opacity
	c.fillStyle = 'black'
	c.fillRect(0,0,canvas.width,canvas.height)
	c.restore()
	
}
animate()


