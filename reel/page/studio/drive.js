import { An as e, D as t, Et as n, H as r, Nn as i, Ot as a, R as o, T as s, Tt as c, V as l, Wn as u, cr as d, d as f, f as p, ft as m, ir as h, mt as g, nr as _, nt as v, pt as y, rr as b, s as x, tt as S, ut as C, wn as w, z as ee, zn as te } from "./three.core.js";
import { n as ne, r as T, t as re } from "./meshopt_decoder.module.js";
import { i as E, l as D, r as O, s as k, t as A, u as ie } from "./glsl.js";
import { facts as ae, grab as oe, through as se } from "./grab.js";
import { n as ce } from "./skin.js";
// site3d/drive/places.js
var j = [
	.62,
	.62,
	.6
], M = [
	.6,
	.4,
	.05
], N = (e, t) => [
	Math.cos(.63 - e) * Math.cos(t),
	Math.sin(t),
	Math.sin(.63 - e) * Math.cos(t)
], P = (e) => ({
	sky: "dubai",
	skyTurn: e,
	sun: {
		dir: N(e, .333),
		color: [
			60,
			48,
			34
		]
	},
	sunShare: .7,
	skyMax: 40,
	ambient: [
		.24,
		.27,
		.33
	],
	sunOn: [
		1.12,
		.95,
		.72
	],
	night: 0,
	dim: .55,
	inside: 1.6,
	screens: .35,
	lamp: .3,
	head: 0,
	tail: .2,
	glow: 0,
	wet: 0,
	pulse: .4
}), F = (e) => ({
	sky: "coast",
	skyTurn: e,
	sun: {
		dir: N(e, .106),
		color: [
			58,
			25,
			7.5
		]
	},
	sunShare: .42,
	skyMax: 40,
	ambient: [
		.42,
		.36,
		.36
	],
	sunOn: [
		1,
		.52,
		.18
	],
	night: .35,
	dim: .55,
	inside: 1.5,
	screens: .5,
	lamp: .5,
	head: .4,
	tail: .5,
	glow: 1,
	wet: 0,
	pulse: .4
}), le = {
	city: {
		name: "City in the rain",
		room: [-4.9, 1.35],
		limit: 50,
		top: 23,
		above: {
			at: [
				-6.4,
				5.6,
				.6
			],
			to: [
				2.6,
				0,
				.2
			],
			fov: 62
		},
		where: "Station Road",
		out: 26,
		exposure: 1.5,
		inside: 2.1,
		env: 1.7,
		screens: 1,
		lamp: 1,
		speeds: [
			0,
			6,
			11,
			16
		],
		bend: 45e-5,
		hill: 0,
		bendAt: 260,
		fogA: [
			.06,
			.05,
			.048
		],
		fogB: [
			.01,
			.011,
			.018
		],
		fog: [
			.0062,
			6,
			.03
		],
		wet: 1,
		rain: 1,
		rainTint: [
			.62,
			.6,
			.6
		],
		tar: [
			.42,
			.42,
			.45
		],
		strip: {
			high: 13,
			left: 5,
			right: 17
		},
		lampRow: [
			8,
			32,
			16,
			0
		],
		lampAt: 1.4,
		lampTint: [
			9,
			6.2,
			3.6
		],
		sweep: [32, 16],
		lanes: [
			[
				2.32,
				.13,
				1,
				0,
				...j
			],
			[
				-1.9,
				.12,
				3,
				6,
				...j
			],
			[
				-5.95,
				.13,
				1,
				0,
				...M
			],
			[
				-8.05,
				.13,
				1,
				0,
				...M
			],
			[
				-11.3,
				.12,
				3,
				6,
				...j
			],
			[
				-14.3,
				.13,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.6,
				1.72,
				1.25
			],
			to: [
				1.7,
				.92,
				-.12
			],
			fov: 44
		},
		glow: 1,
		head: 1,
		sound: {
			rain: .9,
			city: .5
		},
		night: 1,
		ambient: [
			.42,
			.33,
			.26
		],
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["rickshaw"],
				34
			],
			[
				-3.7,
				1,
				9,
				5,
				[
					"saloon",
					"rickshaw",
					"bus",
					"estate"
				]
			],
			[
				-9.7,
				-1,
				9,
				5,
				[
					"saloon",
					"estate",
					"rickshaw"
				]
			],
			[
				-12.9,
				-1,
				7.5,
				5,
				[
					"rickshaw",
					"lorry",
					"saloon",
					"bus"
				]
			]
		]
	},
	hills: {
		name: "Monsoon hills",
		room: [-4.25, .9],
		limit: 40,
		top: 20,
		where: "Ghat road",
		out: 21,
		sky: "hills",
		skyTurn: 0,
		exposure: .92,
		inside: 1.6,
		screens: .35,
		lamp: .3,
		speeds: [
			0,
			6,
			11,
			16
		],
		bend: .0021,
		hill: 22e-5,
		bendAt: 70,
		env: 1,
		fog: [
			.0074,
			10,
			.012
		],
		skyMax: 8,
		wet: .8,
		rain: .8,
		rainTint: [
			.62,
			.64,
			.66
		],
		tar: [
			.62,
			.62,
			.64
		],
		strip: {
			high: 10,
			left: 3.4,
			right: 7.6
		},
		ridge: {
			color: [
				.05,
				.075,
				.05
			],
			at: [
				.23,
				.52,
				.035,
				.86
			],
			turn: 1
		},
		wind: {
			fern: 2,
			bush: 1.5
		},
		lanes: [
			[
				1.86,
				.11,
				1,
				0,
				...j
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...j
			],
			[
				-5.32,
				.11,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.4,
				1.8,
				1.35
			],
			to: [
				1.9,
				.98,
				-.35
			],
			fov: 45
		},
		glow: 1,
		pulse: .3,
		head: .6,
		headPower: .18,
		tail: .5,
		sound: {
			rain: .8,
			wind: .4
		},
		night: .75,
		ambient: [
			.75,
			.78,
			.8
		],
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["lorry"],
			62
		], [
			-3.55,
			-1,
			10,
			4,
			[
				"saloon",
				"lorry",
				"estate",
				"bus"
			]
		]]
	},
	coast: {
		name: "Coast at sunset",
		room: [-4.4, .95],
		limit: 60,
		top: 30,
		where: "Beach Road",
		out: 29,
		sky: "coast",
		skyTurn: 1.117,
		exposure: .82,
		inside: 1.5,
		screens: .5,
		lamp: .5,
		speeds: [
			0,
			7,
			13,
			19
		],
		bend: 5e-4,
		hill: 0,
		bendAt: 210,
		env: 1,
		fog: [
			.0016,
			20,
			.05
		],
		skyMax: 40,
		sun: {
			dir: [
				.878,
				.108,
				-.467
			],
			color: [
				58,
				25,
				7.5
			]
		},
		sunShare: .42,
		wet: 0,
		tar: [
			.95,
			.92,
			.9
		],
		strip: {
			high: 10,
			left: 6,
			right: 8.6
		},
		ridge: {
			color: [
				.055,
				.06,
				.085
			],
			at: [
				.03,
				.6,
				.012,
				.55
			],
			turn: 0
		},
		sea: {
			from: 23.5,
			to: 900,
			level: -2.02,
			foam: 1.6,
			deep: [
				.012,
				.04,
				.055
			]
		},
		wind: {
			coconut: 2.2,
			bush: 1.5
		},
		lanes: [
			[
				1.95,
				.11,
				1,
				0,
				...j
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...j
			],
			[
				-5.45,
				.11,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.5,
				1.55,
				1.5
			],
			to: [
				1.9,
				.95,
				-.55
			],
			fov: 45
		},
		glow: 1.2,
		pulse: .35,
		head: 1,
		headPower: .1,
		tail: .3,
		sound: {
			sea: .8,
			wind: .4
		},
		night: .5,
		ambient: [
			.5,
			.44,
			.42
		],
		sunOn: [
			1.5,
			.62,
			.2
		],
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["rickshaw"],
			70
		], [
			-3.6,
			-1,
			11,
			4,
			[
				"saloon",
				"estate",
				"rickshaw",
				"bus"
			]
		]]
	},
	dubai: {
		name: "Dubai",
		dim: .55,
		room: [-.75, 12.3],
		limit: 100,
		top: 42,
		where: "Exit 47",
		out: 33,
		sky: "dubai",
		skyTurn: -2.4089,
		exposure: 1.4,
		inside: 1.6,
		screens: .35,
		lamp: .3,
		speeds: [
			0,
			11,
			20,
			28
		],
		bend: 16e-5,
		hill: 0,
		bendAt: 420,
		env: .5,
		fog: [
			.00125,
			40,
			.01
		],
		skyMax: 40,
		sun: {
			dir: [
				-.9388,
				.329,
				.0987
			],
			color: [
				60,
				48,
				34
			]
		},
		sunShare: .72,
		wet: 0,
		tar: [
			1,
			.98,
			.95
		],
		strip: {
			high: 46,
			left: 50,
			right: 30
		},
		ridge: {
			color: [
				.16,
				.17,
				.19
			],
			at: [
				.1,
				.55,
				.01,
				.72
			],
			turn: 0,
			city: !0
		},
		wind: {
			date: 1.4,
			bush: 1
		},
		lanes: [
			[
				-1.75,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			],
			[
				1.85,
				.15,
				3,
				9,
				...j
			],
			[
				5.5,
				.15,
				3,
				9,
				...j
			],
			[
				9.15,
				.15,
				3,
				9,
				...j
			],
			[
				13.4,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			],
			[
				20.8,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			],
			[
				24.6,
				.15,
				3,
				9,
				...j
			],
			[
				28.25,
				.15,
				3,
				9,
				...j
			],
			[
				31.9,
				.15,
				3,
				9,
				...j
			],
			[
				35.4,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			]
		],
		follow: {
			at: [
				-6.7,
				1.5,
				-1.35
			],
			to: [
				2.2,
				1.12,
				.55
			],
			fov: 47
		},
		glow: 0,
		pulse: .35,
		head: 0,
		tail: .2,
		sound: { wind: .7 },
		night: 0,
		ambient: [
			.24,
			.27,
			.33
		],
		sunOn: [
			1.12,
			.95,
			.72
		],
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["estate"],
				58
			],
			[
				3.65,
				1,
				22,
				5,
				[
					"saloon",
					"estate",
					"bus"
				]
			],
			[
				7.3,
				1,
				26,
				5,
				["saloon", "estate"]
			],
			[
				10.95,
				1,
				30,
				4,
				["saloon", "estate"]
			],
			[
				22.7,
				-1,
				28,
				5,
				["saloon", "estate"]
			],
			[
				26.4,
				-1,
				25,
				5,
				["saloon", "estate"]
			],
			[
				30.1,
				-1,
				22,
				5,
				[
					"saloon",
					"bus",
					"estate"
				]
			],
			[
				33.6,
				-1,
				19,
				4,
				[
					"lorry",
					"saloon",
					"bus"
				]
			]
		]
	},
	jln: {
		name: "JLN Marg",
		...P(-1.81),
		sheet: "jaipur",
		room: [-4.3, 4.3],
		limit: 60,
		top: 32,
		where: "JLN Marg",
		out: 31,
		exposure: 1.25,
		speeds: [
			0,
			8,
			14,
			20
		],
		bendAt: 260,
		env: .55,
		fog: [
			.0011,
			40,
			.01
		],
		tar: [
			1.35,
			1.32,
			1.28
		],
		strip: {
			high: 14,
			left: 6.5,
			right: 9,
			far: 13
		},
		ridge: {
			color: [
				.19,
				.165,
				.14
			],
			at: [
				.05,
				.6,
				.012,
				.74
			],
			turn: 1
		},
		wind: { bougain: 1.4 },
		lanes: [
			[
				5.12,
				.13,
				1,
				0,
				...j
			],
			[
				1.8,
				.13,
				3,
				6,
				...j
			],
			[
				-1.8,
				.13,
				3,
				6,
				...j
			],
			[
				-5.12,
				.13,
				1,
				0,
				...M
			],
			[
				-9.9,
				.13,
				1,
				0,
				...M
			],
			[
				-13.2,
				.13,
				3,
				6,
				...j
			],
			[
				-16.8,
				.13,
				3,
				6,
				...j
			],
			[
				-20.1,
				.13,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.6,
				1.62,
				1.2
			],
			to: [
				2.2,
				1.06,
				-.42
			],
			fov: 47
		},
		sound: {
			wind: .35,
			city: .3
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				46
			],
			[
				3.6,
				1,
				10,
				4,
				[
					"rickshaw",
					"bus",
					"estate",
					"rickshaw"
				]
			],
			[
				-3.6,
				1,
				16,
				4,
				["saloon", "estate"]
			],
			[
				-11.4,
				-1,
				17,
				5,
				["saloon", "estate"]
			],
			[
				-15,
				-1,
				13,
				5,
				[
					"saloon",
					"bus",
					"estate"
				]
			],
			[
				-18.6,
				-1,
				9,
				4,
				[
					"rickshaw",
					"lorry",
					"saloon"
				]
			]
		]
	},
	pinkcity: {
		name: "Pink City bazaar",
		ground: [
			.55,
			.34,
			.24
		],
		...P(-2.02),
		sheet: "jaipur",
		room: [-4, 1.05],
		limit: 40,
		top: 26,
		where: "Hawa Mahal Road",
		out: 24,
		turns: [[
			352,
			402,
			.01,
			12
		], [
			470,
			520,
			-.01,
			12
		]],
		exposure: 1.25,
		speeds: [
			0,
			5,
			9,
			14
		],
		bendAt: 260,
		env: .55,
		fog: [
			.0014,
			30,
			.01
		],
		tar: [
			1.3,
			1.26,
			1.2
		],
		strip: {
			high: 13,
			left: 4.6,
			right: 16.2,
			far: 19
		},
		ridge: {
			color: [
				.19,
				.165,
				.14
			],
			at: [
				.05,
				.6,
				.012,
				.74
			],
			turn: 1
		},
		lanes: [
			[
				2.12,
				.12,
				1,
				0,
				...j
			],
			[
				-1.7,
				.12,
				2,
				4,
				...j
			],
			[
				-5.05,
				.12,
				1,
				0,
				...M
			],
			[
				-6.55,
				.12,
				1,
				0,
				...M
			],
			[
				-9.9,
				.12,
				2,
				4,
				...j
			],
			[
				-13.6,
				.12,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.5,
				1.66,
				-.9
			],
			to: [
				2.6,
				1.12,
				.18
			],
			fov: 48
		},
		sound: {
			wind: .15,
			city: .8
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["rickshaw"],
				38
			],
			[
				-3.4,
				1,
				7,
				5,
				[
					"rickshaw",
					"saloon",
					"rickshaw",
					"estate"
				]
			],
			[
				-8.2,
				-1,
				8,
				6,
				[
					"rickshaw",
					"saloon",
					"estate"
				]
			],
			[
				-11.8,
				-1,
				6,
				5,
				[
					"rickshaw",
					"lorry",
					"rickshaw",
					"saloon"
				]
			]
		]
	},
	amer: {
		name: "Amer Road, Jal Mahal",
		...F(-2.12),
		sheet: "jaipur",
		room: [-4.2, 1.1],
		limit: 50,
		top: 30,
		where: "Amer Road",
		out: 28,
		turns: [[
			330,
			420,
			.0034,
			25
		], [
			560,
			650,
			-.0034,
			25
		]],
		exposure: .86,
		speeds: [
			0,
			6,
			12,
			18
		],
		bendAt: 260,
		env: 1,
		fog: [
			.0015,
			40,
			.03
		],
		tar: [
			1.2,
			1.16,
			1.1
		],
		strip: {
			high: 10,
			left: 5.2,
			right: 14,
			far: 18
		},
		ring: "amer",
		sea: {
			from: 12.4,
			to: 2600,
			level: -2.2,
			foam: 0,
			calm: .16,
			lake: 1,
			deep: [
				.02,
				.034,
				.034
			],
			banks: [
				.3,
				.22,
				.19,
				.1
			]
		},
		lanes: [
			[
				2.42,
				.13,
				1,
				0,
				...j
			],
			[
				-1.7,
				.13,
				3,
				6,
				...j
			],
			[
				-5.02,
				.13,
				1,
				0,
				...M
			],
			[
				-7.28,
				.13,
				1,
				0,
				...M
			],
			[
				-10.6,
				.13,
				3,
				6,
				...j
			],
			[
				-13.7,
				.13,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.6,
				1.66,
				-1
			],
			to: [
				2.3,
				1.12,
				-.1
			],
			fov: 48
		},
		sound: {
			wind: .5,
			city: .1
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				46
			],
			[
				-3.4,
				1,
				13,
				4,
				[
					"saloon",
					"bus",
					"estate"
				]
			],
			[
				-8.9,
				-1,
				14,
				5,
				[
					"saloon",
					"estate",
					"rickshaw"
				]
			],
			[
				-12.3,
				-1,
				10,
				4,
				[
					"rickshaw",
					"lorry",
					"saloon"
				]
			]
		]
	},
	nahargarh: {
		name: "Nahargarh hill road",
		...F(1.117),
		sheet: "jaipur",
		room: [-4, 1],
		limit: 30,
		top: 24,
		where: "Nahargarh Road",
		out: 22,
		exposure: .8,
		speeds: [
			0,
			5,
			9,
			14
		],
		bendAt: 200,
		wind_: 1,
		env: 1,
		fog: [
			.0016,
			30,
			.02
		],
		tar: [
			1.05,
			1,
			.95
		],
		strip: {
			high: 10,
			left: 3,
			right: 7.4,
			far: 16
		},
		ring: "nahargarh",
		lanes: [
			[
				1.98,
				.11,
				1,
				0,
				...j
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...j
			],
			[
				-5.3,
				.11,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.6,
				1.72,
				1
			],
			to: [
				2.3,
				1.04,
				-.3
			],
			fov: 48
		},
		sound: {
			wind: .7,
			birds: .5
		},
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["saloon"],
			52
		], [
			-3.5,
			-1,
			8,
			4,
			[
				"saloon",
				"rickshaw",
				"estate"
			]
		]]
	},
	statue: {
		name: "Statue Circle, C-Scheme",
		sheet: "jaipur",
		room: [-7.8, 1.2],
		limit: 40,
		top: 26,
		where: "Statue Circle",
		out: 24,
		exposure: 1.35,
		inside: 2,
		env: 1.5,
		screens: 1,
		lamp: 1,
		speeds: [
			0,
			6,
			10,
			15
		],
		bendAt: 260,
		most: 2.6,
		turns: [
			[
				332,
				377,
				-.014,
				12
			],
			[
				377,
				523,
				.01042,
				15
			],
			[
				523,
				568,
				-.014,
				12
			]
		],
		ground: [
			.04,
			.034,
			.032
		],
		ridge: {
			color: [
				.04,
				.036,
				.05
			],
			at: [
				.05,
				.6,
				.008,
				.62
			],
			turn: 1,
			city: !0
		},
		fogA: [
			.2,
			.15,
			.16
		],
		fogB: [
			.026,
			.044,
			.105
		],
		fog: [
			.0032,
			20,
			.03
		],
		wet: 0,
		tar: [
			1.25,
			1.24,
			1.26
		],
		strip: {
			high: 13,
			left: 5,
			right: 11.4,
			far: 20
		},
		lampRow: [
			6.8,
			30,
			9,
			15
		],
		lampTint: [
			8,
			5.6,
			3.2
		],
		sweep: [30, 9],
		lampAt: 1.8,
		night: 1,
		ambient: [
			.34,
			.28,
			.24
		],
		glow: 1,
		head: 1,
		lanes: [
			[
				2.32,
				.13,
				1,
				0,
				...j
			],
			[
				-1.7,
				.12,
				3,
				6,
				...j
			],
			[
				-5.1,
				.12,
				3,
				6,
				...j
			],
			[
				-8.6,
				.13,
				1,
				0,
				...M
			]
		],
		follow: {
			at: [
				-6.6,
				1.68,
				1.1
			],
			to: [
				2.2,
				1.04,
				-.4
			],
			fov: 48
		},
		sound: {
			wind: .1,
			city: .5
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				44
			],
			[
				-3.4,
				1,
				9,
				4,
				[
					"saloon",
					"rickshaw",
					"estate"
				]
			],
			[
				-6.8,
				1,
				12,
				4,
				["saloon", "estate"]
			]
		]
	},
	marine: {
		name: "Marine Drive, Mumbai",
		...F(1.6),
		sheet: "india",
		ringPower: .8,
		room: [-7.9, 1.2],
		limit: 60,
		top: 32,
		where: "Marine Drive",
		out: 28,
		skyPower: .5,
		sun: {
			dir: N(1.6, .106),
			color: [
				20,
				8,
				2.6
			]
		},
		sunShare: .3,
		night: .8,
		inside: 1.9,
		screens: .9,
		lamp: 1,
		head: .9,
		tail: .8,
		glow: .9,
		ambient: [
			.34,
			.29,
			.28
		],
		sunOn: [
			.4,
			.22,
			.11
		],
		exposure: 1.02,
		speeds: [
			0,
			7,
			12,
			18
		],
		bendAt: 260,
		env: .9,
		fog: [
			9e-4,
			60,
			.02
		],
		tar: [
			1.15,
			1.1,
			1.05
		],
		strip: {
			high: 15,
			left: 4.4,
			right: 27,
			far: 31
		},
		ring: "marine",
		wind: { coconut: 2 },
		lampRow: [
			8.6,
			30,
			7,
			15
		],
		lampAt: 1.5,
		lampTint: [
			8,
			5.4,
			2.9
		],
		sweep: [30, 7],
		sea: {
			from: 13.4,
			to: 3e3,
			level: -2.5,
			foam: .5,
			calm: .8,
			rough: .34,
			deep: [
				.01,
				.02,
				.03
			]
		},
		lanes: [
			[
				2.42,
				.13,
				1,
				0,
				...j
			],
			[
				-1.72,
				.13,
				3,
				6,
				...j
			],
			[
				-5.2,
				.13,
				3,
				6,
				...j
			],
			[
				-8.6,
				.13,
				1,
				0,
				...M
			],
			[
				-10.9,
				.13,
				1,
				0,
				...M
			],
			[
				-14.3,
				.13,
				3,
				6,
				...j
			],
			[
				-17.8,
				.13,
				3,
				6,
				...j
			],
			[
				-21.3,
				.13,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.6,
				1.72,
				-1
			],
			to: [
				2.3,
				1.1,
				.12
			],
			fov: 48
		},
		sound: {
			sea: .5,
			city: .4,
			wind: .2
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				46
			],
			[
				-3.45,
				1,
				13,
				4,
				[
					"saloon",
					"estate",
					"bus"
				]
			],
			[
				-6.9,
				1,
				17,
				4,
				["saloon", "estate"]
			],
			[
				-12.6,
				-1,
				17,
				5,
				["saloon", "estate"]
			],
			[
				-16.1,
				-1,
				13,
				5,
				[
					"saloon",
					"bus",
					"estate"
				]
			],
			[
				-19.6,
				-1,
				9,
				3,
				["saloon", "estate"]
			]
		]
	},
	kartavya: {
		name: "Kartavya Path, Delhi",
		...P(-2.02),
		sheet: "india",
		room: [-7.8, 1.2],
		limit: 50,
		top: 30,
		where: "Kartavya Path",
		out: 27,
		most: 2.6,
		turns: [
			[
				332,
				377,
				-.014,
				12
			],
			[
				377,
				523,
				.01042,
				15
			],
			[
				523,
				568,
				-.014,
				12
			]
		],
		exposure: 1.22,
		speeds: [
			0,
			6,
			11,
			16
		],
		bendAt: 260,
		env: .6,
		fog: [
			.0012,
			60,
			.01
		],
		tar: [
			1.35,
			1.32,
			1.28
		],
		strip: {
			high: 12,
			left: 4.6,
			right: 11,
			far: 16
		},
		ridge: {
			color: [
				.12,
				.145,
				.085
			],
			at: [
				.034,
				.7,
				.006,
				.7
			],
			turn: 1
		},
		lanes: [
			[
				2.32,
				.13,
				1,
				0,
				...j
			],
			[
				-1.7,
				.12,
				3,
				6,
				...j
			],
			[
				-5.1,
				.12,
				3,
				6,
				...j
			],
			[
				-8.6,
				.13,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.6,
				1.66,
				1.1
			],
			to: [
				2.3,
				1.1,
				-.4
			],
			fov: 48
		},
		sound: {
			wind: .3,
			birds: .4,
			city: .15
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				50
			],
			[
				-3.4,
				1,
				11,
				3,
				["saloon", "estate"]
			],
			[
				-6.8,
				1,
				14,
				3,
				["saloon", "estate"]
			]
		]
	},
	ladakh: {
		name: "Ladakh mountain road",
		...P(3.07),
		sheet: "india",
		ringPower: .92,
		room: [-4, 1],
		limit: 40,
		top: 28,
		where: "Leh road",
		out: 23,
		exposure: 1.12,
		speeds: [
			0,
			6,
			11,
			16
		],
		bendAt: 240,
		env: .65,
		fog: [
			4e-4,
			80,
			.01
		],
		tar: [
			1.25,
			1.24,
			1.24
		],
		strip: {
			high: 10,
			left: 4,
			right: 7.4,
			far: 14
		},
		ring: "ladakh",
		wind: { poplar: 1.5 },
		lanes: [
			[
				1.98,
				.11,
				1,
				0,
				...j
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...M
			],
			[
				-5.3,
				.11,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.6,
				1.7,
				-.9
			],
			to: [
				2.3,
				1.14,
				.1
			],
			fov: 48
		},
		sound: { wind: .8 },
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["estate"],
			58
		], [
			-3.5,
			-1,
			10,
			4,
			[
				"lorry",
				"saloon",
				"estate"
			]
		]]
	},
	rann: {
		name: "Rann of Kutch road",
		...F(.4),
		sheet: "india",
		room: [-4, 1],
		limit: 80,
		top: 38,
		where: "White Rann",
		out: 26,
		exposure: .84,
		speeds: [
			0,
			9,
			17,
			24
		],
		bendAt: 320,
		env: 1,
		fog: [
			32e-5,
			160,
			.05
		],
		tar: [
			1.1,
			1.05,
			1
		],
		strip: {
			high: 7,
			left: 4.6,
			right: 8,
			far: 20
		},
		salt: {
			level: -1.25,
			to: 3e3,
			light: [
				.8,
				.66,
				.57
			],
			water: [.55, 1]
		},
		lanes: [
			[
				1.98,
				.11,
				1,
				0,
				...j
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...j
			],
			[
				-5.3,
				.11,
				1,
				0,
				...j
			]
		],
		follow: {
			at: [
				-6.6,
				1.66,
				1.2
			],
			to: [
				2.3,
				1.02,
				-.35
			],
			fov: 48
		},
		sound: { wind: .7 },
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["estate"],
			70
		], [
			-3.5,
			-1,
			14,
			3,
			[
				"saloon",
				"lorry",
				"estate"
			]
		]]
	}
};
for (let e of Object.values(le)) {
	let t = [...new Set(e.lanesUsed.filter((e) => e[1] > 0).map((e) => e[0]))].map((e) => ({ y: e })), n = e.lanesUsed.filter((e) => e[1] < 0).sort((e, t) => Math.abs(e[0]) - Math.abs(t[0]))[0];
	t.length < 2 && n && t.push({
		y: n[0],
		oncoming: !0
	}), e.mine = t.sort((e, t) => t.y - e.y);
}
function ue(e, t) {
	return {
		uGo: { value: 0 },
		uTime: { value: 0 },
		uWay: { value: D() },
		uMove: { value: new b(0, 1, 0) },
		uFogA: { value: new p(...e.fogA ?? [
			0,
			0,
			0
		]) },
		uFogB: { value: new p(...e.fogB ?? [
			0,
			0,
			0
		]) },
		uFog: { value: new h(...e.fog, e.skyMax ?? 60) },
		uSky: { value: t ?? null },
		uSkyTurn: { value: e.skyTurn ?? 0 },
		uSkyPower: { value: e.skyPower ?? 1 },
		uClip: { value: -99 },
		uSpeed: { value: 0 },
		uRun: { value: 0 },
		uTurned: { value: 0 }
	};
}
var I = (e, t = {}) => ({
	...e ? { SKY: "" } : {},
	...t
});
async function de(t, { color: n = !1, repeat: r = !1, aniso: i = 4, mips: a = !0, flip: o = !0 } = {}) {
	let s = await se(new u(), t);
	return s.flipY = o, s.colorSpace = n ? e : "", s.wrapS = r ? w : f, s.wrapT = r === "both" ? w : f, s.anisotropy = i, s.generateMipmaps = a, s.minFilter = a ? v : S, s;
}
function L(e) {
	if (!e.folds) return null;
	let t = e.L, n = {};
	for (let r in e.folds) {
		let { at: i, x: a } = e.folds[r];
		n[r] = {
			to: Math.max(.9, i - .6),
			x: [
				a.at(-1) - t,
				...a,
				a[0] + t
			]
		};
	}
	return (r, i, a, o) => {
		let s = -i, c = s > e.road[1] ? s - e.road[1] : e.road[0] - s, l = c > .25 ? n[s > e.road[1] ? "left" : "right"] : null;
		if (!l) {
			a[o] = a[o + 1] = a[o + 2] = 0;
			return;
		}
		let u = (r % t + t) % t, d = l.x, f = 0, p = d.length - 1;
		for (; p - f > 1;) {
			let e = f + p >> 1;
			d[e] <= u ? f = e : p = e;
		}
		let m = Math.min(1, (c - .25) / (l.to - .25));
		a[o] = u - d[f], a[o + 1] = d[p] - u, a[o + 2] = m * m * (3 - 2 * m);
	};
}
var R = (e, t, n) => {
	let r = L(t), i = n.length / 4, a = new Float32Array(i * 3);
	if (r) for (let e = 0; e < i; e++) r(n[e * 4], n[e * 4 + 2], a, e * 3);
	e.setAttribute("fold", new l(a, 3));
};
function et(e, t, n, r) {
	let a = new y(new te(900, 48, 24), new i({
		uniforms: {
			...e,
			...n ? {
				uRidge: { value: new p(...n.color) },
				uRidgeAt: { value: new h(...n.at) }
			} : {},
			...r ? {
				uRing: { value: r.tex },
				uRingAt: { value: new h(r.low, r.high, r.top, r.power ?? 1) },
				uTurned: e.uTurned
			} : {}
		},
		defines: I(t, n?.city ? { TOWERS: "" } : {}),
		side: 1,
		depthWrite: !1,
		depthTest: !1,
		vertexShader: "varying vec3 vP; varying float vFar; void main() { vP = position + cameraPosition; vFar = 0.; gl_Position = projectionMatrix * vec4(mat3(viewMatrix) * position, 1.); }",
		fragmentShader: A + (n ? k : "") + (r ? `${n ? "" : "uniform float uTurned;"} uniform sampler2D uRing; uniform vec4 uRingAt; vec3 ring(vec3 c, vec3 d) { float up = d.y / max(length(d.xz), .001), v = (up - uRingAt.x) / (uRingAt.y - uRingAt.x); if (v > 1.) return c; float a = atan(d.z, d.x) + uTurned; vec2 uv = vec2(fract(a * .15915494), clamp(v, .002, .998)); vec2 gx = vec2(dFdx(d.x * d.z) * 0. + .00024, 0.); vec4 t = textureGrad(uRing, uv, gx, vec2(0., gx.x * 4.)); return mix(c, t.rgb * t.rgb * uRingAt.z * uRingAt.w, t.a); }` : "") + `void main() { vec3 d = normalize(vP - cameraPosition); vec3 c = skyAt(d, 0.); ${window.HOLES ? "if (d.y < -.012) { gl_FragColor = vec4(1., 0., 1., 1.); return; }" : ""} ${n ? "if (d.y < .5) c = ridges(c, d);" : ""} ${r ? "c = ring(c, d);" : ""} gl_FragColor = vec4(c, 1.);` + E + "}"
	}));
	return a.frustumCulled = !1, a.renderOrder = -20, a.layers.enable(2), a;
}
function tt(e, t, n, r, a, s) {
	let c = (n) => {
		let [o, c] = n.split("~"), l = o % 10, u = o % 100 >= 10;
		return l === 1 ? nt(e, t) : new i({
			...c ? {
				transparent: !0,
				depthWrite: !1
			} : {},
			...l === 3 ? { alphaToCoverage: !0 } : {},
			uniforms: {
				...e,
				uEdge: { value: a.L * 2 - 60 },
				uLake: { value: s ?? -99 },
				uAnchor: { value: a.anchor ?? 0 },
				uSheet: { value: r },
				uEmit: { value: a.emit * (a.glowKeep ?? .8) },
				uTop: { value: a.top },
				uFlicker: { value: 1 }
			},
			defines: I(t, {
				...l === 2 ? { GLASS: "" } : l === 3 ? { CUT: "" } : {},
				...u ? { ONCE: "" } : {},
				...c ? { FLIP: "" } : {},
				...+o >= 1e3 ? { RIGID: "" } : {}
			}),
			side: 2,
			vertexShader: `${O} attribute vec4 color; attribute vec3 fold; uniform float uLake, uTime, uAnchor; varying vec2 vUv; varying vec3 vL; varying vec3 vN; varying float vX, vUp; void main() { vUv = uv; vL = color.rgb; vec3 q0 = (modelMatrix * vec4(position, 1.)).xyz; vX = q0.x; vUp = q0.y;
#ifdef FLIP
  float dp = max(0., q0.y - uLake); q0.y = uLake - dp; q0.x += (sin(dp * 2.1 + uTime * 1.5 + q0.x * .21) + .6 * sin(dp * 5.3 - uTime * 2.3 + q0.x * .5)) * (.05 + .035 * dp);
#endif
#ifdef RIGID
  float ax = uAnchor; vec4 w = lineAt(ax); float cw = cos(w.w), sw = sin(w.w); vec3 p = vec3(w.x + (q0.x - ax) * cw - q0.z * sw, q0.y + w.z, w.y + q0.z * cw + (q0.x - ax) * sw + uMove.x); p = turned(p); heading = w.w;
#else
  vec3 p = folded(q0, fold);
#endif
  vN = facing(normal);
  vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; if (dot(vN, cameraPosition - p) < 0.) { vec4 b = projectionMatrix * vec4(q.xy, q.z - .04 - vFar * .002, 1.); gl_Position.z = b.z / b.w * gl_Position.w; } }`,
			fragmentShader: `${A} uniform sampler2D uSheet; uniform float uEmit, uTop, uClip, uEdge, uLake; varying vec2 vUv; varying vec3 vL, vN; varying float vX, vUp; void main() { if (vP.y < uClip) discard; vec4 t = texture2D(uSheet, vUv); float al = 1.;
#ifdef ONCE
  if (hash(gl_FragCoord.xy * .37) < smoothstep(uEdge * .82, uEdge, vX)) discard;
#endif
#ifdef CUT
  al = clamp((t.a - .5) / max(fwidth(t.a), .0001) + .5, 0., 1.); if (al < .06) discard; t.a = 1.;
#endif
#ifdef FLIP
  if (vUp < uLake) discard; vec3 W = normalize(cameraPosition - vP); al = mix(.30, .86, pow(1. - clamp(W.y, 0., 1.), 3.)); t.rgb *= vec3(.86, .92, .90);
#endif

#ifdef GLASS
  vec3 V = normalize(cameraPosition - vP), N = normalize(vN); if (dot(N, V) < 0.) N = -N; vec3 R = reflect(-V, N); float g = 1. - t.a, f = .16 + .84 * pow(1. - max(dot(N, V), 0.), 5.); vec3 c = t.rgb * vL * vL * uTop * mix(1., .55, g) + skyAt(normalize(vec3(R.x, max(R.y, -.05) * (1. + .02 * sin(vP.y * 1.7)), R.z)), 2.5) * g * f * 1.1;
#else
  vec3 c = t.rgb * vL * vL * uTop + t.rgb * (1. - t.a) * uEmit;
#endif
  gl_FragColor = vec4(air(c), al);` + E + "}"
		});
	}, l = {}, u = new o(), d = [];
	n.scene.updateMatrixWorld(!0);
	let f = [];
	n.scene.traverse((e) => {
		e.isMesh && f.push(e);
	});
	let p = L(a), m = new b();
	for (let e of f) {
		let t = e.geometry.attributes.position, n = new Float32Array(t.count * 3);
		if (p) for (let r = 0; r < t.count; r++) m.fromBufferAttribute(t, r).applyMatrix4(e.matrixWorld), p(m.x, m.z, n, r * 3);
		e.geometry.setAttribute("fold", new x(n, 3));
	}
	for (let e = 0; e < 3; e++) {
		let t = new o();
		for (let n of f) {
			let r = +n.material.name.slice(4) || 0, i = Math.floor(r / 10) % 10;
			if (!(i && i - 1 !== e)) for (let e of Math.floor(r / 100) % 10 && s !== void 0 ? [r + "", r + "~"] : [r + ""]) {
				let r = new y(n.geometry, l[e] ??= c(e));
				r.matrixAutoUpdate = !1, r.matrix.copy(n.matrixWorld), r.frustumCulled = !1, r.layers.enable(2), e.endsWith("~") && (r.renderOrder = -.5), t.add(r);
			}
		}
		u.add(t), d.push(t);
	}
	return {
		g: u,
		copies: d,
		move(e, t) {
			let n = a.L, r = -n - 34, i = t.getWorldDirection(new b());
			d.forEach((o, s) => {
				let c = ((s * n - e - r) % (3 * n) + 3 * n) % (3 * n) + r;
				o.position.x = c;
				for (let e in l) +e.split("~")[0] >= 1e3 && Math.floor(parseInt(e) / 10) % 10 - 1 === s && (l[e].uniforms.uAnchor.value = a.anchor + c);
				o.visible = (i.x > -.35 || c < t.position.x + 12) && (i.x < .35 || c + n > t.position.x - 12);
			});
		}
	};
}
var nt = (e, t) => new i({
	uniforms: e,
	defines: I(t),
	side: 2,
	transparent: !0,
	depthWrite: !1,
	vertexShader: `${O} varying vec2 vUv; void main() { vUv = uv; vec3 p = bent((modelMatrix * vec4(position, 1.)).xyz); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
	fragmentShader: `${A} uniform float uTime; varying vec2 vUv; void main() { vec2 a = fract(vUv * 1.); float y = vUv.y, t = uTime; float n = noise(vec2(vUv.x * 13., y * 7. + t * 2.3)) * .55 + noise(vec2(vUv.x * 34. + 7., y * 15. + t * 3.4)) * .45, edge = smoothstep(0., .22, vUv.x + (n - .5) * .25) * smoothstep(1., .78, vUv.x + (n - .5) * .25); float al = smoothstep(.22, .72, n) * edge * .92; vec3 c = skyAt(vec3(0., 1., 0.), 5.) * mix(.55, 1.05, n); gl_FragColor = vec4(air(c), al);` + E + "}"
});
function rt(e, t, n, r) {
	let a = ot(), o = n.length * 3, s = new Float32Array(o * 4), c = new Float32Array(o * 2);
	for (let e = 0; e < 3; e++) n.forEach(([t, i, a, o, l], u) => {
		let d = e * n.length + u;
		s.set([
			t + e * r,
			a,
			-i,
			o
		], d * 4), c.set([l, u * .618 % 1], d * 2);
	});
	a.setAttribute("at", new l(s, 4)), a.setAttribute("way", new l(c, 2)), a.instanceCount = o;
	let u = new y(a, new i({
		uniforms: {
			...e,
			uLoop: { value: r * 3 },
			uFrom: { value: -r - 34 }
		},
		defines: I(t),
		transparent: !0,
		depthWrite: !1,
		side: 2,
		vertexShader: `${O} ${st} attribute vec4 at; attribute vec2 way; varying vec2 vQ, vS; void main() { vec3 p = bent(vec3(rolled(at.x), at.yz)); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); vQ = position.xy; vS = way; q.xy += position.xy * vec2(1., .42) * at.w; gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${A} uniform float uTime; varying vec2 vQ, vS; void main() { float r = length(vQ); if (r > 1.) discard; vec2 p = vQ * vec2(2.2, 1.2) + vS.y * 40. + vec2(uTime * .025, 0.); float n = noise(p) * .6 + noise(p * 2.7 + uTime * .03) * .3 + noise(p * 6.) * .1, a = smoothstep(1., .15, r) * smoothstep(.22, .78, n) * vS.x * smoothstep(4., 22., vFar); vec3 d = normalize(vP - cameraPosition); gl_FragColor = vec4(skyAt(normalize(vec3(d.x, .05, d.z)), 4.) * 1.02, a);` + E + "}"
	}));
	return u.frustumCulled = !1, u.renderOrder = 4, u;
}
function it(e, t, n, r) {
	let o = new a(1, 1, 60, 40), s = o.attributes.position;
	for (let e = 0; e < s.count; e++) {
		let t = s.getX(e) * 2, r = s.getY(e) + .5;
		s.setXYZ(e, Math.sign(t) * t * t * 850 + 40, n.level, -(n.from + (n.to - n.from) * r * r));
	}
	o.computeBoundingSphere();
	let c = new y(o, new i({
		uniforms: {
			...e,
			uSunDir: { value: new b(...r.dir) },
			uSunColor: { value: new p(...r.color) },
			uDeep: { value: new p(...n.deep) },
			uBanks: { value: new h(...n.banks ?? [
				0,
				0,
				0,
				0
			]) },
			uShore: { value: new _(n.from, n.foam) },
			uCalm: { value: n.calm ?? 1 },
			uRough: { value: n.rough ?? 0 }
		},
		defines: I(t),
		depthWrite: !n.lake,
		side: 2,
		vertexShader: `${O} varying vec2 vW; void main() { vec3 q0 = position; vW = vec2(position.x, -position.z); q0.z += lineAt(q0.x).y + uMove.x; q0 = turned(q0); vP = q0; vec4 q = viewMatrix * vec4(q0, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${A} uniform float uTime, uRun, uCalm, uRough; uniform vec3 uSunDir, uSunColor, uDeep; uniform vec4 uBanks; uniform vec2 uShore; varying vec2 vW;
vec3 wave(vec2 p, vec2 d, float f, float s, float t) { float a = dot(p, d) * f + t * s; float c = sin(a); return vec3(d * f * cos(a) * exp(c - 1.), exp(c - 1.)); }
void main() { vec2 w = vec2(vW.x + uRun, vW.y); float t = uTime, far = vFar; vec2 g = vec2(0.); float h = 0., a = .30, f = .22; vec2 d = normalize(vec2(.18, -1.)); for (int i = 0; i < 9; i++) { vec3 q = wave(w + g * .6, d, f, 1.05 * sqrt(f * 9.8) * .55, t); float k = smoothstep(2.6 / max(f, .01) * 32., 0., far); g += q.xy * a * mix(.35, 1., k); h += q.z * a; a *= .70; f *= 1.55; d = normalize(mat2(.76, -.65, .65, .76) * d + vec2(0., -.35)); }
  float small = noise(w * 2.1 + t * .7) - noise(w * 2.1 + vec2(.35, 0.) + t * .7), small2 = noise(w * 2.1 + t * .7 + 9.) - noise(w * 2.1 + vec2(0., .35) + t * .7 + 9.); g += vec2(small, small2) * .5 * smoothstep(160., 10., far); g *= uCalm;
  vec3 V = normalize(cameraPosition - vP), N = normalize(vec3(-g.x * .42, 1., g.y * .42)); N = normalize(mix(N, vec3(0., 1., 0.), smoothstep(60., 700., far) * .62)); float cv = max(dot(N, V), .02), fr = .02 + .98 * pow(1. - cv, 5.); vec3 R = reflect(-V, N); R.y = abs(R.y) + .015 + uRough * smoothstep(15., 260., far); R = normalize(R); vec3 up = skyAt(R, 3.) * (1. - uRough * .9); if (uBanks.w > 0.) up = mix(uBanks.rgb, up, smoothstep(uBanks.w * .45, uBanks.w * 1.5, R.y + .25 * uBanks.w * noise(R.xz * 5. / max(length(R.xz), .1)))); vec3 c = mix(uDeep * (1. + .8 * h), up, fr);
  float s = max(dot(R, uSunDir), 0.); c += uSunColor * (pow(s, 900.) * 1.6 + pow(s, 140.) * .10) * smoothstep(0., .2, fr + .1);
  float shore = vW.y - uShore.x, swash = uShore.y * (1.3 + .55 * sin(t * .55 + noise(vec2(w.x * .06, 1.)) * 6.) + .7 * noise(vec2(w.x * .21, t * .12))), line = smoothstep(1.2, 0., abs(shore - swash)) + smoothstep(1.6, 0., abs(shore - swash * 2.1 - 2.)) * .55 + smoothstep(2.2, 0., abs(shore - swash * 3.4 - 6.)) * .3, bub = noise(w * vec2(1.7, 3.4)) * .6 + noise(w * vec2(5., 7.) + t * .4) * .5; float foam = uShore.y > 0. ? clamp(line * smoothstep(.30, .78, bub + line * .22), 0., 1.) : 0.; c = mix(c, skyAt(vec3(0., 1., 0.), 6.) * 1.25 + uSunColor * .008, foam * .85); float al = smoothstep(swash - 1.1, swash + .4, shore); if (al < .01) discard;
  gl_FragColor = vec4(air(c), al);` + E + "}",
		transparent: !0
	}));
	return c.frustumCulled = !1, c.renderOrder = -1, c;
}
function at(e, t, n, r) {
	let o = new a(1, 1, 70, 70), s = o.attributes.position;
	for (let e = 0; e < s.count; e++) {
		let t = s.getX(e) * 2, r = s.getY(e) * 2;
		s.setXYZ(e, Math.sign(t) * Math.abs(t) ** 3 * n.to, n.level, -Math.sign(r) * Math.abs(r) ** 3 * n.to);
	}
	o.computeBoundingSphere();
	let c = new y(o, new i({
		uniforms: {
			...e,
			uSunDir: { value: new b(...r.dir) },
			uSunColor: { value: new p(...r.color) },
			uLight: { value: new p(...n.light) },
			uWater: { value: new b(...n.water) }
		},
		defines: I(t),
		side: 2,
		vertexShader: `${O} varying vec2 vW; void main() { vec3 q0 = position; vW = vec2(position.x, -position.z); q0.z += lineAt(clamp(q0.x, -300., 500.)).y + uMove.x; q0 = turned(q0); vP = q0; vec4 q = viewMatrix * vec4(q0, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${A} uniform float uTime, uRun; uniform vec3 uSunDir, uSunColor, uLight, uWater; varying vec2 vW;
float plates(vec2 p, out float id) { vec2 b = floor(p), f = fract(p); float d1 = 9., d2 = 9.; id = 0.; for (int j = -1; j < 2; j++) for (int i = -1; i < 2; i++) { vec2 g = vec2(i, j), c = b + g, o = vec2(hash(c), hash(c + 17.3)) * .8 + .1; float d = length(g + o - f); if (d < d1) { d2 = d1; d1 = d; id = hash(c + 5.1); } else if (d < d2) d2 = d; } return d2 - d1; }
void main() { vec2 w = vec2(vW.x + uRun, vW.y); float far = vFar, near = smoothstep(75., 8., far), id, side = abs(vW.y + 1.6);
  float broad = noise(w * .013) * .55 + noise(w * .037 + 3.) * .30 + noise(w * .11 + 9.) * .15, water = smoothstep(uWater.x, uWater.x + .05, broad) * smoothstep(7., 12., side), damp_ = smoothstep(uWater.x - .16, uWater.x, broad);
  float e = plates(w * .62 + noise(w * 1.1) * .5, id), ridge_ = smoothstep(.16, .02, e) * near, fine = (noise(w * 9.) - .5) * near + (noise(w * 2.3) - .5) * smoothstep(160., 20., far);
  vec3 V = normalize(cameraPosition - vP); float grain = 1. + .20 * fine + .07 * (id - .5) * near + .26 * (broad - .5); vec3 c = uLight * vec3(.86, .85, .84) * grain; c *= mix(vec3(1.), vec3(.50, .44, .41), ridge_ * .72 * (1. - water)); c += uLight * .34 * smoothstep(.10, .03, abs(e - .15)) * near * (1. - water); c *= mix(vec3(1.), vec3(.74, .70, .69), damp_ * .75);
  vec2 g = vec2(noise(w * 1.7 + uTime * .5) - .5, noise(w * 1.7 - uTime * .4 + 7.) - .5) * .05 * smoothstep(90., 6., far); vec3 N = normalize(vec3(g.x, 1., g.y)), R = reflect(-V, N); R.y = abs(R.y) + .004; R = normalize(R); float cv = max(dot(N, V), 0.), fr = .03 + .97 * pow(1. - cv, 4.); vec3 mir = skyAt(R, 1.5); float s = max(dot(R, uSunDir), 0.); mir += uSunColor * (pow(s, 1600.) * 2. + pow(s, 200.) * .10);
  c = mix(c, mix(c * .55, mir, fr), water); vec3 Rs = normalize(vec3(R.x, max(R.y, .03), R.z)); c += (skyAt(Rs, 5.) * .30 + uSunColor * pow(s, 24.) * .012) * pow(1. - cv, 5.) * (1. - water) * uWater.y;
  gl_FragColor = vec4(air(c), 1.);` + E + "}"
	}));
	return c.frustumCulled = !1, c.renderOrder = -1, c;
}
var ot = () => {
	let e = new r();
	return e.setAttribute("position", new x(new Float32Array([
		-1,
		-1,
		0,
		1,
		-1,
		0,
		1,
		1,
		0,
		-1,
		1,
		0
	]), 3)), e.setIndex([
		0,
		1,
		2,
		0,
		2,
		3
	]), e;
}, st = "uniform float uGo, uLoop, uFrom; float rolled(float x) { return mod(x - uGo - uFrom, uLoop) + uFrom; }";
function ct(e, t, n, r = 1) {
	let a = ot(), o = n.glow.length * 3, s = new Float32Array(o * 4), c = new Float32Array(o * 3), u = new Float32Array(o);
	for (let e = 0; e < 3; e++) n.glow.forEach((t, r) => {
		let i = e * n.glow.length + r;
		s.set([
			t[0] + e * n.L,
			t[2],
			-t[1],
			t[7] === void 0 || t[7] === e ? t[3] : 0
		], i * 4), c.set(t.slice(4, 7), i * 3), u[i] = t[8] ?? 1e4;
	});
	R(a, n, s), a.setAttribute("rig", new l(u, 1)), a.setAttribute("at", new l(s, 4)), a.setAttribute("tint", new l(c, 3)), a.instanceCount = o;
	let d = new y(a, new i({
		uniforms: {
			...e,
			uLoop: { value: n.L * 3 },
			uFrom: { value: -n.L - 34 },
			uGain: { value: r }
		},
		defines: I(t),
		transparent: !0,
		depthWrite: !1,
		blending: 2,
		vertexShader: `${O} ${st} attribute vec4 at; attribute vec3 tint, fold; attribute float rig; varying vec2 vQ; varying vec3 vC; void main() { vec3 o = vec3(rolled(at.x), at.yz), p = rig > 5000. ? folded(o, fold) : stand(o, rig); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); vC = tint; vQ = position.xy; float s = at.w * (1. + vFar * .010); q.xy += position.xy * s; q.z += min(.4, s * .4); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${A} uniform float uGain; varying vec2 vQ; varying vec3 vC; void main() { float r = length(vQ); if (r > 1.) discard; float a = exp(-r * r * 34.) * 2.2 + pow(1. - r, 3.) * .16; float f = exp(-pow(max(0., vFar - uFog.y) * uFog.x, 1.25) * .6); gl_FragColor = vec4(vC * a * uGain * f, 1.);` + E + "}"
	}));
	return d.frustumCulled = !1, d.renderOrder = 8, d.layers.enable(2), d;
}
function lt(e, t, n, r = -.09) {
	let o = new a(1, 1, 24, 24), s = o.attributes.position;
	for (let e = 0; e < s.count; e++) {
		let t = s.getX(e) * 2, n = s.getY(e) * 2;
		s.setXYZ(e, Math.sign(t) * Math.abs(t) ** 3 * 1100, r, -Math.sign(n) * Math.abs(n) ** 3 * 1100);
	}
	o.computeBoundingSphere();
	let c = new y(o, new i({
		uniforms: {
			...e,
			uEarth: { value: new p(...n) }
		},
		defines: I(t),
		side: 2,
		vertexShader: `${O} varying vec2 vW; void main() { vec3 q0 = turned(position); vW = position.xz; vP = q0; vec4 q = viewMatrix * vec4(q0, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${A} uniform float uRun; uniform vec3 uEarth; varying vec2 vW; void main() { vec2 w = vec2(vW.x + uRun, vW.y); float n = noise(w * .08) * .6 + noise(w * .5) * .3 + noise(w * 2.7) * .1; gl_FragColor = vec4(air(uEarth * (.7 + .6 * n)), 1.);` + E + "}"
	}));
	return c.frustumCulled = !1, c.renderOrder = -1.5, c;
}
function ut(e, t, n, r, a, o, s, c) {
	let u = ot(), d = n.length, f = new Float32Array(d * 4), p = new Float32Array(d * 3), m = new Float32Array(d);
	n.forEach(([e, t, n, i, a, o = 1, s, c = 1e4], l) => {
		m[l] = c, f.set([
			e,
			n,
			-t,
			i
		], l * 4), p.set([
			r.turn === void 0 ? a : r.turn + (a - 3.14) * .07,
			o,
			l * .618 % 1
		], l * 3);
	}), R(u, c, f), u.setAttribute("at", new l(f, 4)), u.setAttribute("way", new l(p, 3)), u.setAttribute("rig", new l(m, 1)), u.instanceCount = d;
	let h = new y(u, new i({
		uniforms: {
			...e,
			uLoop: { value: o },
			uFrom: { value: s },
			uTree: { value: a },
			uSize: { value: new _(r.size, r.top) },
			uWind: { value: r.wind ?? 1 }
		},
		defines: I(t),
		side: 2,
		alphaToCoverage: !0,
		vertexShader: `${O} ${st} uniform vec2 uSize; uniform float uTime, uWind; attribute vec4 at; attribute vec3 way, fold; attribute float rig; varying vec2 vUv; varying vec3 vWay; void main() { vec3 base = vec3(rolled(at.x), at.yz); vec3 p = rig > 5000. ? folded(base, fold) : stand(base, rig); vec3 to = cameraPosition - p; float a = atan(-to.z, to.x) - way.x; vWay = vec3(a / .78539816, way.y, 0.); vec3 right = normalize(vec3(-to.z, 0., to.x)) * -1.; float s = uSize.x * at.w; vUv = position.xy * .5 + .5; float sway = sin(uTime * 1.3 + way.z * 40. + base.x * .1) * .012 * uWind * vUv.y * vUv.y * s; p += right * (position.x * s * .5 + sway); p.y += vUv.y * s; vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${A} uniform sampler2D uTree; uniform vec2 uSize; uniform float uClip; varying vec2 vUv; varying vec3 vWay; vec4 view(float i) { i = mod(i, 8.); vec2 c = vec2(mod(i, 4.), floor(i / 4.)); vec2 uv = clamp(vUv, .004, .996); return texture2D(uTree, vec2((c.x + uv.x) / 4., 1. - (c.y + 1. - uv.y) / 2.)); } void main() { if (vP.y < uClip) discard; float i = floor(vWay.x), f = smoothstep(.3, .7, fract(vWay.x)); vec4 a = view(i), b = view(i + 1.), t = mix(a, b, f); float al = t.a; al = clamp((al - .42) / max(fwidth(al), .0001) + .5, 0., 1.); if (al < .06) discard; vec3 c = t.rgb * t.rgb * uSize.y * vWay.y; gl_FragColor = vec4(air(c), al);` + E + "}"
	}));
	return h.frustumCulled = !1, h.layers.enable(2), h;
}
function dt(e, t, n, r, o, s) {
	let [c, l] = r.road, u = l - c, d = new a(1, 1, 220, 4);
	{
		let e = d.attributes.position;
		for (let t = 0; t < e.count; t++) {
			let n = e.getX(t) + .5, r = n < .3 ? -90 + 300 * n : 150 * (n - .3) + 1010 * (n - .3) * (n - .3);
			e.setXYZ(t, r, 0, -(c + (.5 + e.getY(t)) * u));
		}
		d.computeBoundingSphere();
	}
	let f = n.lanes, g = n.wet ?? 0, _ = {
		...e,
		uL: { value: r.L },
		uTop: { value: r.top },
		uRoad: { value: o },
		uTar: { value: s.color },
		uTarN: { value: s.normal },
		uMirror: { value: null },
		uMirrorM: { value: new m() },
		uMirrorOn: { value: 0 },
		uWet: { value: g },
		uRain: { value: n.rain ?? 0 },
		uShade: { value: null },
		uShadeM: { value: new m() },
		uSun: { value: new h(...n.sun?.dir ?? [
			0,
			1,
			0
		], n.sunShare ?? 0) },
		uTone: { value: new p(...n.tar ?? [
			1,
			1,
			1
		]) },
		uHead: { value: 0 },
		uTail: { value: 0 },
		uBrake: { value: 1 }
	}, v = f.map(([e, t, n, r, i, a, o]) => `{ float e = fwidth(q.y) * .7 + .004, a = smoothstep(${(t / 2).toFixed(3)} + e, ${(t / 2).toFixed(3)} - e, abs(q.y - (${(-e).toFixed(3)})));${r ? ` float t = mod(q.x, ${(n + r).toFixed(2)}), ex = fwidth(q.x) + .01; a *= smoothstep(-ex, ex, t) * smoothstep(${n.toFixed(2)} + ex, ${n.toFixed(2)} - ex, t);` : ""} mark = mix(mark, vec4(${i.toFixed(3)}, ${a.toFixed(3)}, ${o.toFixed(3)}, 1.), a * wear); }`).join("\n"), b = new y(d, new i({
		uniforms: _,
		defines: I(t, n.sun ? { SUN: "" } : {}),
		extensions: {},
		vertexShader: `${O} varying vec2 vAt; void main() { vAt = position.xz; vec3 p = bent(position); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${A} varying vec2 vAt; uniform float uGo, uL, uTop, uTime, uMirrorOn, uWet, uRain, uSpeed, uHead, uTail, uBrake; uniform vec4 uSun; uniform vec3 uTone; uniform sampler2D uRoad, uTar, uTarN, uMirror, uShade; uniform mat4 uMirrorM, uShadeM;
vec2 ripple(vec2 p, float t) { vec2 c = floor(p), n = vec2(0.); for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { vec2 g = c + vec2(i, j); float h = hash(g), k = fract(t + h); vec2 d = p - g - vec2(hash(g + 7.1), hash(g + 3.7)); float r = length(d), w = sin((r - k * 1.1) * 26.) * exp(-abs(r - k * 1.1) * 9.) * (1. - k) * step(r, 1.2); n += d / max(r, .02) * w; } return n; }
void main() {
  float flat_ = vAt.y, own = vP.z; vec2 q = vec2(vAt.x + uGo, flat_); vec3 V = normalize(cameraPosition - vP);
  vec3 tar = texture2D(uTar, q / 3.2).rgb, big = texture2D(uTar, q.yx / 17. + .37).rgb; float patchy = noise(q * vec2(.11, .5)); tar = tar * mix(.72, 1.18, big.r * 2.2) * mix(.88, 1.08, patchy) * uTone;
  float track = (abs(mod(flat_ + 1.75 + 35., 3.5) - 1.75) - .78) / .30; track = exp(-track * track); tar *= 1. - .10 * track;                                      // darker where tyres run
  vec4 mark = vec4(0.); float wear = .55 + .45 * smoothstep(.16, .42, texture2D(uTar, q / 1.7).g + patchy * .16);
  ${v}
  vec3 base = mix(tar, mark.rgb, mark.a * .9), l = texture2D(uRoad, vec2(fract(q.x / uL), (${(-c).toFixed(3)} - flat_) / ${u.toFixed(3)})).rgb; l = l * l * uTop;
#ifdef SUN
  { vec4 s = uShadeM * vec4(vP, 1.); vec3 c = s.xyz / s.w * .5 + .5; float lit = 1.; if (c.x > 0. && c.x < 1. && c.y > 0. && c.y < 1.) { lit = 0.; for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) lit += step(c.z - .0022, texture2D(uShade, c.xy + vec2(i, j) * .0011).r); lit /= 9.; } l *= mix(1. - uSun.w, 1., lit); }
#endif
  if (uHead > 0.) { float d = vP.x - 2.2, near = smoothstep(.1, 3., d); vec2 z = (vec2(own) + vec2(.62, -.62)) / (.45 + .135 * max(d, 0.)); l += uHead * vec3(1., .97, .90) * near * (exp(-z.x * z.x) + exp(-z.y * z.y)) * 26. / (26. + d * d) * smoothstep(75., 25., d); }
  if (uTail > 0.) { float d = clamp(-2.25 - vP.x, 0., 30.); l += uTail * vec3(1., .05, .03) * smoothstep(0., .5, d) * exp(-d * .55) * exp(-own * own * .5) * .42 * uBrake; }
  float pool = smoothstep(.40, .66, noise(q * vec2(.13, .55)) * .62 + noise(q * vec2(.6, 1.7)) * .38 + track * .07), wet = uWet * mix(.45, 1., pool); vec3 n2 = texture2D(uTarN, q / 3.2).xyz * 2. - 1.; vec2 bump = n2.xy * mix(1., .10, pool * uWet) * mix(.35, .16, uWet); if (uRain > 0. && vFar < 40.) bump += ripple(q * 5.5, uTime * 1.6) * uRain * .10 * smoothstep(40., 8., vFar) * mix(.35, 1., pool);
  base *= mix(1., .46, wet); vec3 c = base * l;
  float cosV = max(V.y, .001), fres = .02 + .98 * pow(1. - cosV, 5.); vec3 R = reflect(-V, normalize(vec3(bump.x * .5, 1., bump.y * .5)));
  vec3 refl; float lod = mix(4.2, .6, pool * uWet);
  if (uMirrorOn > 0.) { vec4 s = uMirrorM * vec4(vP.x, 0., vP.z, 1.); vec2 uv = s.xy / s.w * .5 + .5; float reach = mix(.055, .012, pool) * (.35 + 5. / (vFar + 4.)); uv += bump * vec2(.05, .12) * (.3 + 3. / (vFar + 3.)); refl = vec3(0.); float k = 0.; for (int i = -3; i <= 3; i++) { float f = float(i) / 3., wg = exp(-f * f * 1.6); refl += textureLod(uMirror, clamp(uv + vec2(0., f * reach), .002, .998), lod).rgb * wg; k += wg; } refl /= k; }
  else { refl = min(skyAt(vec3(R.x, abs(R.y), R.z), 5.), vec3(1.6)) * mix(1., .42, uWet); refl *= mix(clamp(dot(l, vec3(.5)), .25, 1.), 1., uWet); }
  c += refl * fres * mix(.10, 1., wet) * mix(1., 1.6, uWet);
  gl_FragColor = vec4(air(c), 1.);` + E + "}"
	}));
	return b.frustumCulled = !1, b.renderOrder = -2, {
		m: b,
		u: _
	};
}
function en(e, t, n) {
	let r = Math.round((n ? 1500 : 4200) * (t.rain ?? 0)), a = ot(), o = new Float32Array(r * 4);
	for (let e = 0; e < o.length; e++) o[e] = Math.random();
	a.setAttribute("at", new l(o, 4)), a.instanceCount = r;
	let s = new y(a, new i({
		uniforms: {
			...e,
			uTint: { value: new p(...t.rainTint ?? [
				.5,
				.52,
				.58
			]) },
			uInside: { value: 0 }
		},
		transparent: !0,
		side: 2,
		depthWrite: !1,
		blending: 1,
		vertexShader: "uniform float uTime, uSpeed, uGo, uInside; attribute vec4 at; varying float vA; varying vec2 vQ; void main() { vec3 box = vec3(26., 9., 18.), v = vec3(-uSpeed, -8.6 - at.w * 1.8, .7); vec3 o = cameraPosition + vec3(4., 0., 0.); vec3 p = at.xyz * box + v * vec3(0., uTime, uTime) - vec3(uGo, 0., 0.); p = mod(p - o + box * .5, box) + o - box * .5; vec3 dir = normalize(v); vec4 a = viewMatrix * vec4(p, 1.), b = viewMatrix * vec4(p - v * .020, 1.); vec2 s = normalize((b.xy / -b.z - a.xy / -a.z) + 1e-5); vec2 side = vec2(-s.y, s.x); vec4 q = mix(a, b, position.y * .5 + .5); q.xy += side * position.x * (.0022 + .0007 * -q.z); vA = smoothstep(.6, 2.2, -a.z) * smoothstep(13., 6., -a.z) * step(.05, p.y); vec3 c = abs(p - vec3(-.1, .75, 0.)); if (c.x < 2.4 && c.y < .85 && c.z < .95) vA = 0.; if (uInside > .5 && length(p - cameraPosition) < 2.) vA = 0.; vQ = position.xy; gl_Position = projectionMatrix * q; }",
		fragmentShader: "uniform vec3 uTint; varying float vA; varying vec2 vQ; float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9, 78.2))) * 43758.5); } void main() { float a = (1. - vQ.x * vQ.x) * (1. - vQ.y * vQ.y * .8) * vA; if (a < .01) discard; gl_FragColor = vec4(uTint, a * .55);" + E + "}"
	}));
	return s.frustumCulled = !1, s.renderOrder = 9, s;
}
function tn(e, t) {
	let n = ot(), r = /* @__PURE__ */ new Float32Array(360);
	for (let e = 0; e < 90; e++) r.set([
		Math.random(),
		e % 4,
		Math.random(),
		Math.random()
	], e * 4);
	n.setAttribute("at", new l(r, 4)), n.instanceCount = 90;
	let a = new y(n, new i({
		uniforms: {
			...e,
			uTint: { value: new p(...t.rainTint ?? [
				.5,
				.52,
				.58
			]) }
		},
		transparent: !0,
		depthWrite: !1,
		vertexShader: "uniform float uTime, uSpeed; attribute vec4 at; varying vec2 vQ; varying float vA; void main() { float k = fract(at.x + uTime * (.9 + at.w * .5)), sp = uSpeed; float front = step(at.y, 1.5), side = mod(at.y, 2.) * 2. - 1.; vec3 p = vec3(mix(-1.55, 1.05, front) - k * (.5 + sp * .085) * mix(1., .55, front), .10 + k * (.10 + sp * .022) * (.6 + at.z * .8), side * (.80 + k * .28 * at.z)); vec4 q = viewMatrix * vec4(p, 1.); float s = .10 + k * (.22 + sp * .016); q.xy += position.xy * s; vQ = position.xy; vA = (1. - k) * smoothstep(0., .12, k) * smoothstep(4., 18., sp) * .075 * mix(1., .5, front); gl_Position = projectionMatrix * q; }",
		fragmentShader: "uniform vec3 uTint; varying vec2 vQ; varying float vA; float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9, 78.2))) * 43758.5); } void main() { float r = dot(vQ, vQ); if (r > 1.) discard; gl_FragColor = vec4(uTint, (1. - r) * (1. - r) * vA * (.55 + .45 * hash(floor(vQ * 9.) + vA)));" + E + "}"
	}));
	return a.frustumCulled = !1, a.renderOrder = 7, a;
}
function nn(e, t, r, i) {
	let a = new d(4, 4, {
		type: ee,
		minFilter: v,
		magFilter: S,
		generateMipmaps: !0
	}), o = new n(), s = new m();
	new m(), o.layers.set(2);
	let c = new b(), l = new b(), u = new b(), f = new _();
	return {
		rt: a,
		cam: o,
		M: s,
		scale: i ? .38 : .5,
		render(n) {
			e.getDrawingBufferSize(f);
			let i = Math.max(64, Math.round(f.x * this.scale)), d = Math.max(64, Math.round(f.y * this.scale));
			(a.width !== i || a.height !== d) && a.setSize(i, d), n.updateMatrixWorld(), c.setFromMatrixPosition(n.matrixWorld), l.set(0, 0, -1).transformDirection(n.matrixWorld), u.set(0, 1, 0).transformDirection(n.matrixWorld), c.y = -c.y, l.y = -l.y, u.y = -u.y, o.position.copy(c), o.up.copy(u), o.lookAt(l.add(c)), o.near = n.near, o.far = n.far, o.updateMatrixWorld(), o.projectionMatrix.copy(n.projectionMatrix), o.projectionMatrixInverse.copy(n.projectionMatrixInverse), s.copy(o.projectionMatrix).multiply(o.matrixWorldInverse);
			let p = e.toneMapping, m = t.background;
			e.toneMapping = 0, t.background = null, r.uClip.value = -.02, e.setRenderTarget(a), e.clear(), e.render(t, o), e.setRenderTarget(null), r.uClip.value = -99, e.toneMapping = p, t.background = m;
		},
		close() {
			a.dispose();
		}
	};
}
function rn(e, t, n, r) {
	let i = new d(1024, 1024, { depthTexture: new s(1024, 1024) }), a = new c(-4, 4, 2.6, -2.6, 1, 30), o = new b(...n), l = r.map((e) => e.visible), u = t.background;
	a.position.copy(o).multiplyScalar(14), a.lookAt(0, .4, 0), a.updateMatrixWorld();
	for (let e of r) e.visible = !1;
	return t.background = null, t.overrideMaterial = new g({ side: 2 }), e.setRenderTarget(i), e.clear(), e.render(t, a), e.setRenderTarget(null), t.overrideMaterial.dispose(), t.overrideMaterial = null, t.background = u, r.forEach((e, t) => {
		e.visible = l[t];
	}), {
		rt: i,
		m: new m().multiplyMatrices(a.projectionMatrix, a.matrixWorldInverse)
	};
}
function an(e, t, n, r, i, a, o, s = 60) {
	let l = i.L, u = new d(2048, 256, {
		type: ee,
		minFilter: v,
		magFilter: S,
		generateMipmaps: !0,
		wrapS: w
	}), f = new c(-l / 2, l / 2, a, 0, .1, s), m = e.toneMapping, h = t.background, g = r.uFog.value.x, _ = n.sky.visible, y = e.getClearAlpha(), b = e.getClearColor(new p());
	f.layers.set(2), e.toneMapping = 0, t.background = null, r.uFog.value.x = 0, n.sky.visible = !1, r.uGo.value = 0;
	let x = n.walls.copies.map((e) => [e.position.x, e.visible]);
	n.walls.copies.forEach((e, t) => {
		e.position.x = (t - 1) * l, e.visible = !0;
	});
	for (let e of o) e.visible = !1;
	e.setClearColor(0, 0), e.setRenderTarget(u), e.clear(), e.autoClear = !1;
	for (let [n, r] of [[-1, 0], [1, 128]]) f.position.set(l / 2, 0, 0), f.lookAt(l / 2, 0, n * 10), f.updateMatrixWorld(), u.viewport.set(0, r, 2048, 128), u.scissor.set(0, r, 2048, 128), u.scissorTest = !0, e.setRenderTarget(u), e.render(t, f);
	e.setRenderTarget(null), e.autoClear = !0, u.scissorTest = !1, u.viewport.set(0, 0, 2048, 256), e.setClearColor(b, y), e.toneMapping = m, t.background = h, r.uFog.value.x = g, n.sky.visible = _;
	for (let e of o) e.visible = !0;
	return n.walls.copies.forEach((e, t) => {
		[e.position.x, e.visible] = x[t];
	}), u;
}
function on(e, t, r, i, a) {
	let o = new d(a ? 448 : 896, a ? 160 : 320, {
		type: ee,
		minFilter: S,
		magFilter: S,
		samples: a ? 0 : 4
	}), s = new n(36, 2.8, .1, 1200), c = new m();
	return s.layers.enable(2), s.position.set(-2.5, 1.12, 0), s.lookAt(-30, .75, 0), s.updateMatrixWorld(), c.copy(s.projectionMatrix).multiply(s.matrixWorldInverse), {
		rt: o,
		M: c,
		render(n, r) {
			let a = e.toneMapping, c = t.background, l = n.map((e) => e.visible), u = r.uMirrorOn.value, d = i.walls.copies.map((e) => e.visible);
			n.forEach((e) => {
				e.visible = !1;
			}), r.uMirrorOn.value = 0, i.walls.copies.forEach((e) => {
				e.visible = e.position.x < 0;
			}), e.toneMapping = 0, t.background = null, e.setRenderTarget(o), e.clear(), e.render(t, s), e.setRenderTarget(null), e.toneMapping = a, t.background = c, r.uMirrorOn.value = u, n.forEach((e, t) => {
				e.visible = l[t];
			}), i.walls.copies.forEach((e, t) => {
				e.visible = d[t];
			});
		},
		close() {
			o.dispose();
		}
	};
}
function sn(e, t, n) {
	let r = (e) => {
		let t = e.axis, n = new b(0, 0, -1).addScaledVector(t, t.z).normalize();
		return [
			e.node.position,
			n,
			new b().crossVectors(t, n)
		];
	}, [a, o, s] = r(n.Wiper1), [c, l, u] = r(n.Wiper2), d = new y(t.geometry, new i({
		uniforms: {
			...e,
			uWipe: { value: 0 },
			p1: { value: a },
			a1: { value: o },
			b1: { value: s },
			p2: { value: c },
			a2: { value: l },
			b2: { value: u },
			uWorld: { value: null }
		},
		transparent: !0,
		depthWrite: !1,
		side: 2,
		vertexShader: "varying vec3 vG; varying vec3 vP; varying float vFar; varying vec4 vS; void main() { vec4 w = modelMatrix * vec4(position, 1.); vG = vP = w.xyz; vec4 q = viewMatrix * w; vFar = 1.; gl_Position = vS = projectionMatrix * q; }",
		fragmentShader: `${A} uniform float uWipe; uniform sampler2D uWorld; varying vec4 vS; uniform vec3 p1, a1, b1, p2, a2, b2; varying vec3 vG;
      float dry(vec3 p, vec3 a, vec3 b, float r0, float r1, float reach) { vec3 d = vG - p; float x = dot(d, a), y = dot(d, b), r = length(vec2(x, y)), f = atan(y, x) / reach; if (r < r0 || r > r1 || f < 0. || f > 1.) return 9.; float w = acos(1. - 2. * f) * .15915494; float s1 = uWipe - w, s2 = uWipe - 1. + w; s1 = s1 < 0. ? s1 + 1. : s1; s2 = s2 < 0. ? s2 + 1. : s2; return min(s1, s2); }
      vec4 layer(vec2 q, float size, float since, float seed) { vec2 g = q / size, c = floor(g); float h = hash(c + seed), k = hash(c * 1.7 + seed + 3.), born = h * 1.4; if (since < born * .9 || k < .55) return vec4(0.); vec2 o = vec2(hash(c + 7. + seed), hash(c + 13. + seed)) * .5 - .25, d = g - c - .5 - o; float r = mix(.12, .34, k * k), l = length(d * vec2(1., .82)) / r; if (l > 1.) return vec4(0.); return vec4(d / r, l, 1.); }
      void main() { float since = min(dry(p1, a1, b1, .10, .605, 1.5), dry(p2, a2, b2, .10, .505, 1.4)); vec2 q = vec2(vG.z, vG.y * 1.75); vec4 d = layer(q, .0105, since, 0.); if (d.w == 0.) d = layer(q + .37, .0056, since, 5.); if (d.w == 0.) d = layer(q + .11, .021, since * .55, 9.); if (d.w == 0.) { float film = smoothstep(.07, .0, since) * .16; if (film < .004) discard; gl_FragColor = vec4(textureLod(uWorld, vec2(vS.x / vS.w * .5 + .5, .3), 6.).rgb, film); } else { float z = sqrt(max(0., 1. - d.z * d.z)); vec2 o = d.xy * vec2(-.30, .34) * (1.1 - .5 * z); vec3 c = textureLod(uWorld, clamp(vec2(vS.x / vS.w * .5 + .5, .47) + o, .01, .99), 3.4).rgb, up = textureLod(uWorld, vec2(vS.x / vS.w * .5 + .5, .25), 7.).rgb; c = mix(c, up * .55, smoothstep(.05, .75, d.y)) * mix(.62, 1.12, z); c += up * smoothstep(.26, .06, length(d.xy - vec2(-.28, .40))) * .8; gl_FragColor = vec4(c, smoothstep(1., .70, d.z) * .78); } ` + E + "}"
	}));
	return d.renderOrder = 6, d.frustumCulled = !1, d;
}
function cn(e, t) {
	let n = ot(), r = (e) => [1, -1].flatMap((t) => [
		[
			1.98,
			.715,
			.64 * t,
			1,
			0
		],
		[
			-2.17,
			.895,
			.6 * t,
			-1,
			0
		],
		[
			1.77,
			.765,
			.77 * t,
			1,
			t > 0 ? 2 : 1
		],
		[
			e ? -2.17 : -2.135,
			e ? .87 : .93,
			.632 * t,
			-1,
			t > 0 ? 2 : 1
		],
		[
			.68,
			1.062,
			.925 * t,
			0,
			t > 0 ? 2 : 1
		],
		[
			-2.2,
			e ? .871 : .93,
			(e ? .506 : .452) * t,
			-1,
			3
		]
	]), a = r(!1), o = a.map((e) => e[4]), s = new l(new Float32Array(a.flatMap((e) => e.slice(0, 4))), 4), c = !1;
	n.setAttribute("at", s), n.setAttribute("kind", new l(new Float32Array(o), 1)), n.instanceCount = a.length;
	let u = new y(n, new i({
		uniforms: {
			...e,
			uOn: { value: 0 },
			uBrake: { value: 1 },
			uTurn: { value: new b() },
			uMuch: { value: t.night ?? 0 }
		},
		transparent: !0,
		depthWrite: !1,
		blending: 2,
		vertexShader: "uniform vec3 uTurn; uniform float uMuch; attribute vec4 at; attribute float kind; varying vec2 vQ; varying float vF, vK, vT; void main() { vT = kind; vec3 d = normalize(cameraPosition - at.xyz); vF = step(0., at.w); float side = at.w == 0. ? abs(d.z) * step(0., d.z * at.z) : d.x * at.w; vK = smoothstep(.15, .95, side); if (kind > .5) vK = smoothstep(-.1, .5, side) * (kind < 1.5 ? uTurn.x : kind < 2.5 ? uTurn.y : uTurn.z); vec4 q = viewMatrix * vec4(at.xyz, 1.); vQ = position.xy; float near = length(q.xyz); q.xyz *= 1. - min(.30, .05 * near) / near; q.xy += position.xy * (kind > .5 ? mix(.13, .30, uMuch) * (at.w == 0. ? .45 : 1.) : mix(.42, 1.15, vF)) * (.4 + .6 * vK); gl_Position = projectionMatrix * q; if (vK < .004) gl_Position = vec4(2., 2., 2., 1.); }",
		fragmentShader: "uniform float uOn, uMuch, uBrake; varying vec2 vQ; varying float vF, vK, vT; float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9, 78.2))) * 43758.5); } void main() { float r = length(vQ); if (r > 1.) discard; float a = exp(-r * r * 60.) * mix(.25, 1.2, vF) + pow(1. - r, 4.) * mix(.14, .20, vF); vec3 c = mix(vec3(1., .05, .03) * uBrake, vec3(1., .97, .92), vF) * max(uOn, (1. - vF) * step(1.5, uBrake) * .7) * mix(uMuch, 1., (1. - vF) * step(1.5, uBrake) * .5); if (vT > .5) { a = exp(-r * r * 26.) * 1.5 + pow(1. - r, 3.) * .35; c = vT < 2.5 ? vec3(1., .36, .02) : vec3(.95, .97, 1.) * .8; } gl_FragColor = vec4(c * a * vK, 1.);" + E + "}"
	}));
	return u.frustumCulled = !1, u.renderOrder = 8, u.layers.enable(2), u.dress = (e) => {
		(e = !!e) !== c && (c = e, r(e).forEach((e, t) => s.setXYZW(t, e[0], e[1], e[2], e[3])), s.needsUpdate = !0);
	}, u;
}
// site3d/drive/traffic.js
var z = [
	[
		.62,
		.62,
		.6
	],
	[
		.42,
		.43,
		.45
	],
	[
		.03,
		.03,
		.035
	],
	[
		.2,
		.01,
		.012
	],
	[
		.05,
		.1,
		.24
	],
	[
		.16,
		.17,
		.18
	],
	[
		.5,
		.47,
		.4
	],
	[
		.6,
		.6,
		.62
	],
	[
		.2,
		.05,
		.03
	],
	[
		.08,
		.16,
		.12
	]
], ln = [
	[
		.55,
		.06,
		.05
	],
	[
		.04,
		.22,
		.42
	],
	[
		.05,
		.3,
		.16
	]
], un = [
	[
		.62,
		.3,
		.03
	],
	[
		.05,
		.2,
		.42
	],
	[
		.45,
		.06,
		.04
	]
], dn = {
	saloon: [[
		2.18,
		.62,
		.66
	], [
		-2.2,
		.66,
		.86
	]],
	estate: [[
		2.18,
		.62,
		.66
	], [
		-2.05,
		.66,
		.95
	]],
	rickshaw: [[
		1.26,
		.05,
		.72
	], [
		-1.27,
		.5,
		.79
	]],
	lorry: [[
		3.88,
		.88,
		1.04
	], [
		-3.98,
		.93,
		.85
	]],
	bus: [[
		5.46,
		.92,
		.72
	], [
		-5.46,
		1.02,
		1
	]]
}, er = {
	saloon: 4.6,
	estate: 4.5,
	rickshaw: 2.6,
	lorry: 8,
	bus: 11
};
function tr(e, n, a, s, c, u) {
	let d = new o(), f = [], m = c.span ?? 470, h = -120, g = ((e) => () => (e = e * 16807 % 0x7fffffff) / 0x7fffffff)(73);
	for (let [e, t, n, r, i, a] of s) {
		let o = g() * 40, s = m / r;
		for (let l = 0; l < r; l++) {
			let r = i[Math.floor(g() * i.length)];
			f.push({
				kind: r,
				y: -e,
				way: t,
				speed: n,
				x: a || o + g() * s * .45,
				lead: a,
				tint: (r === "bus" ? ln : r === "lorry" ? un : z)[Math.floor(g() * 9) % (r === "bus" || r === "lorry" ? 3 : 10)],
				n: g()
			}), o += t < 0 && c.mine?.some((t) => t.oncoming && t.y === e) ? l % 2 ? s * 2 - 26 : 26 : s;
		}
	}
	let _ = {
		...e,
		uGlow: { value: c.night ?? 0 },
		uAmb: { value: new p(...c.ambient ?? [
			.4,
			.4,
			.4
		]) },
		uSunD: { value: c.sun ? {
			x: c.sun.dir[0],
			y: c.sun.dir[1],
			z: c.sun.dir[2]
		} : {
			x: 0,
			y: 1,
			z: 0
		} },
		uSunC: { value: new p(...c.sunOn ?? [
			0,
			0,
			0
		]) },
		uWet: { value: c.wet ?? 0 }
	}, v = "vec3 put(vec3 p, vec4 at) { p.xz *= at.w; vec4 w = lineAt(at.x); float c = cos(w.w), s = sin(w.w); p = vec3(p.x * c - p.z * s, p.y, p.z * c + p.x * s); return bent(vec3(at.x, 0., at.z)) + turned(p); }", b = new i({
		uniforms: _,
		defines: n ? { SKY: "" } : {},
		vertexShader: `${O} ${v} attribute vec4 color, at; attribute vec3 tint; varying vec4 vC; varying vec3 vN, vT; varying float vH, vO; void main() { vO = uv.x * uv.x; vC = vec4(color.rgb * color.rgb, color.a * 8.); vT = tint; vec3 n = normal; n.xz *= at.w; vN = n; vec3 p = put(position, at); vH = position.y; vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${A} uniform vec3 uAmb, uSunC, uSunD; uniform float uGlow, uClip; varying vec4 vC; varying vec3 vN, vT; varying float vH, vO; void main() { if (vP.y < uClip) discard; float k = floor(vC.a + .5); vec3 N = normalize(vN), V = normalize(cameraPosition - vP), a = k == 1. ? vT : vC.rgb, sky = skyAt(normalize(vec3(N.x, abs(N.y) * .8 + .15, N.z)), 6.);
      float up = N.y * .5 + .5, low = smoothstep(.05, .9, vH); vec3 c = ${(c.dim ?? 1).toFixed(2)} * a * (mix(uAmb, sky, float(${+!!n}) * .5) * mix(.25, 1., up) * min(1., vO * 1.15) + uSunC * max(dot(N, uSunD), 0.) * smoothstep(.12, .5, vO)); vec3 R = reflect(-V, N); float f = pow(1. - max(dot(N, V), 0.), 5.);
      if (k == 1. || k == 2. || k == 3.) c += skyAt(normalize(vec3(R.x, abs(R.y) + .02, R.z)), 2.) * (k == 3. ? a * .7 : vec3((k == 2. ? .06 : .045) + .8 * f)) * mix(.3, 1., low) * smoothstep(.02, .45, vO);
      if (k == 4.) c = mix(a * .5 * sky + .1, a * 7., uGlow); if (k == 5.) c = a * mix(.16, 2.6, uGlow); if (k == 6.) c = mix(vec3(.03), a * .9, uGlow); gl_FragColor = vec4(air(c), 1.);` + E + "}"
	}), S = [];
	a.scene.updateMatrixWorld(!0), a.scene.traverse((e) => {
		let n = e.isMesh && e.material.name;
		if (!n) return;
		let i = n.replace("-far", ""), a = f.filter((e) => e.kind === i);
		if (!a.length) return;
		let o = e.geometry.clone();
		for (let [e, t] of [
			["position", 3],
			["normal", 3],
			["uv", 2]
		]) {
			let n = o.attributes[e], r = new Float32Array(n.count * t);
			for (let e = 0; e < n.count; e++) for (let i = 0; i < t; i++) r[e * t + i] = n.getComponent(e, i);
			o.setAttribute(e, new x(r, t));
		}
		o.applyMatrix4(e.matrixWorld);
		let s = new r();
		s.index = o.index;
		for (let e of [
			"position",
			"normal",
			"color",
			"uv"
		]) s.setAttribute(e, o.attributes[e]);
		let c = new l(new Float32Array(a.length * 4), 4).setUsage(t), p = new l(new Float32Array(a.length * 3), 3).setUsage(t);
		s.setAttribute("at", c), s.setAttribute("tint", p), s.instanceCount = 0;
		let m = new y(s, b);
		m.frustumCulled = !1, m.layers.enable(u), m.visible = !1, d.add(m), S.push({
			at: c,
			tint: p,
			mine: a,
			m,
			g: s,
			far: n !== i
		});
	});
	let C = () => {
		let e = new r();
		return e.setAttribute("position", new x(new Float32Array([
			-1,
			-1,
			0,
			1,
			-1,
			0,
			1,
			1,
			0,
			-1,
			1,
			0
		]), 3)), e.setIndex([
			0,
			1,
			2,
			0,
			2,
			3
		]), e;
	}, w = C(), ee = new l(new Float32Array(f.length * 4), 4).setUsage(t);
	w.setAttribute("at", ee), w.setAttribute("len", new l(new Float32Array(f.map((e) => er[e.kind])), 1)), w.instanceCount = f.length;
	let te = new y(w, new i({
		uniforms: _,
		transparent: !0,
		depthWrite: !1,
		vertexShader: `${O} ${v} attribute vec4 at; attribute float len; varying vec2 vQ; void main() { vQ = position.xy; vec3 p = put(vec3(position.x * (len * .5 + .55), .012, -position.y * 1.35), at); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: "varying vec2 vQ; varying float vFar; void main() { vec2 d = smoothstep(vec2(1.), vec2(.35), abs(vQ)); gl_FragColor = vec4(0., 0., 0., d.x * d.y * .72 * smoothstep(260., 60., vFar)); }"
	}));
	te.frustumCulled = !1, te.renderOrder = 1, d.add(te);
	let ne = c.night ?? 0, T;
	if (ne > .05) {
		let e = C(), r = f.length * 4, a = [], o = [];
		for (let e of f) for (let [t, [n, r, i]] of dn[e.kind].entries()) for (let e of [-1, 1]) a.push(n, i, r * e, t ? .55 : 1.25), o.push(...t ? [
			.85,
			.04,
			.02
		] : [
			1,
			.93,
			.78
		]);
		T = new l(new Float32Array(r * 4), 4).setUsage(t), e.setAttribute("at", T), e.setAttribute("off", new l(new Float32Array(a), 4)), e.setAttribute("tint", new l(new Float32Array(o), 3)), e.instanceCount = r;
		let s = new y(e, new i({
			uniforms: _,
			defines: n ? { SKY: "" } : {},
			transparent: !0,
			depthWrite: !1,
			blending: 2,
			vertexShader: `${O} ${v} attribute vec4 at, off; attribute vec3 tint; varying vec2 vQ; varying vec3 vC; void main() { vec3 p = put(off.xyz, at); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); vec3 d = normalize(cameraPosition - p); float face = d.x * at.w * sign(off.x), front = step(0., off.x); float k = smoothstep(.0, mix(.5, .85, front), face); vC = tint * k; vQ = position.xy; float s = off.w * (.35 + vFar * .010) * k; q.xy += position.xy * s; q.z += .15; gl_Position = projectionMatrix * q; }`,
			fragmentShader: `${A} uniform float uGlow, uWet; varying vec2 vQ; varying vec3 vC; void main() { float r = length(vQ); if (r > 1.) discard; float a = exp(-r * r * 30.) * 2.4 + pow(1. - r, 3.) * mix(.10, .30, uWet); gl_FragColor = vec4(vC * a * uGlow * exp(-pow(max(0., vFar - uFog.y) * uFog.x, 1.25) * .5), 1.);` + E + "}"
		}));
		s.frustumCulled = !1, s.renderOrder = 8, s.layers.enable(u), d.add(s);
	}
	let re = 0;
	for (let e of f) Object.assign(e, {
		v: e.speed,
		over: 0,
		wish: 0,
		stuck: 0,
		dodge: 0
	});
	let D = (e, t, n) => n && !e.lead && e.y * Math.sign(n.z) > 1.4 && e.y * Math.sign(n.z) < Math.abs(n.z) + 2 && Math.abs(e.x - n.x) < er[e.kind] / 2 + 3.4 ? -60 : 0, k = 0;
	return {
		group: d,
		all: f,
		long: er,
		get passed() {
			return k;
		},
		clear({ y: e, oncoming: t }, n) {
			let r = "";
			for (let t of f) {
				if (Math.abs(t.y + t.over + e) > 1.75) continue;
				let i = er[t.kind] / 2 + 2.3, a = t.way * t.v - n;
				(t.x >= 0 ? t.x - i < 3 + Math.max(0, -a) * (t.way < 0 ? 6.5 : 1.5) : -t.x - i < 2.5 + Math.max(0, a) * 1.8) && (r = t.way < 0 ? "oncoming" : "beside");
			}
			return r;
		},
		step(e, t, { me: n = 0, manual: r = !1, side: i = null, bend: a = null } = {}) {
			re += e;
			let o = {
				gap: 1e3,
				speed: 0,
				kind: "",
				right: -99,
				left: 99
			};
			for (let i of f) {
				if (i.lead && !r) {
					i.free = !1, i.v = t, i.x += (i.lead + 7 * Math.sin(re * .11 + i.n * 6) - i.x) * (1 - Math.exp(-.5 * e)), i.over += (0 - i.over) * (1 - Math.exp(-e));
					continue;
				}
				i.lead && !i.free && (i.free = !0, i.cruise = Math.max((c.limit ?? 40) / 3.6 * (.78 + .1 * (i.n % 3)), t * .8));
				let s = i.lead ? i.cruise : i.speed;
				a && (s = Math.min(s, Math.sqrt(2.3 / Math.max(1e-5, 2 * Math.abs(a(i.x + 8 * i.way))))));
				let l = er[i.kind] / 2;
				for (let e of f) if (e !== i && e.way === i.way && Math.abs(e.y - i.y) < 1.75) {
					let t = (e.x - i.x) * i.way;
					t > 0 && t < 40 && (s = Math.min(s, Math.max(0, e.v + (t - l - er[e.kind] / 2 - 4) * .5)));
				}
				let u = Math.abs(i.y + i.over + n) < 1.55 + (i.kind === "bus" || i.kind === "lorry" ? .45 : .1), d = -i.x * i.way, p = d - l - 2.3;
				if (u && r && d > 0 && d < 45 && (s = Math.min(s, Math.max(0, (i.way > 0 ? t : 0) + (p - (i.way > 0 ? 4 : 9)) * .6))), r && i.way < 0 && u && p < 9 && i.v < .8 && t < 1.5 ? i.stuck += e : u || (i.stuck = 0), i.stuck > 1.6 && i.dodge <= 0 && (i.dodge = 9), i.dodge > 0 && (i.dodge -= e, p < 7 && u && (s = -1.8), i.x < -9 && (i.dodge = 0)), i.v += Math.max((i.lead ? -4.5 : -7.5) * e, Math.min(2.2 * e, s - i.v)), i.x += (i.way * i.v - t) * e, i.way > 0 && (i.x > 3 ? i.front = !0 : i.x < -3 && i.front && (i.front = !1, r && k++)), (i.x < h || i.x > h + m) && (i.front = !1, i.x = ((i.x - h) % m + m) % m + h, i.v = i.lead ? i.cruise : i.speed), i.wish > 0 && (i.wish -= e), i.over += ((i.dodge > 0 ? -Math.sign(i.y) * 3.3 : i.wish > 0 ? -1.15 * i.way : 0) - i.over) * (1 - Math.exp(-1.4 * e)), Math.abs(i.x) < l + 2.25) {
					let e = -(i.y + i.over), t = 1.86 + (i.kind === "bus" || i.kind === "lorry" ? .34 : i.kind === "rickshaw" ? -.22 : 0);
					e < n ? o.right = Math.max(o.right, e + t) : o.left = Math.min(o.left, e - t);
				}
				let g = i.x - l - 2.3;
				u && i.x > 0 && g < o.gap && (o.gap = g, o.speed = i.way * i.v, o.kind = i.kind);
			}
			let s = (e) => e.y + e.over + Math.sin(re * .4 + e.n * 9) * .08;
			for (let e of S) {
				let t = 0;
				e.mine.forEach((n, r) => {
					D(n, r, i) || Math.abs(n.x) > 46 !== e.far || (e.at.setXYZW(t, n.x, 0, s(n), n.way), e.tint.setXYZ(t++, ...n.tint));
				}), e.g.instanceCount = t, e.m.visible = t > 0, e.at.needsUpdate = e.tint.needsUpdate = !0;
			}
			return f.forEach((e, t) => {
				let n = s(e) + D(e, t, i);
				if (ee.setXYZW(t, e.x, 0, n, e.way), T) for (let r = 0; r < 4; r++) T.setXYZW(t * 4 + r, e.x, 0, n, e.way);
			}), ee.needsUpdate = !0, T && (T.needsUpdate = !0), o;
		},
		hear(e) {
			let t = null;
			for (let n of f) n.way > 0 && n.x > 4 && n.x < 55 && Math.abs(n.y + e) < 2 && (!t || n.x < t.x) && (t = n);
			return t && (t.wish = 6), t?.kind;
		},
		close() {
			d.traverse((e) => {
				e.geometry?.dispose(), e.material?.dispose();
			});
		}
	};
}
var B = {
	from_: .35,
	to: 1.45359,
	tail: 1.47359,
	end: 1.97581
}, V, H, U, nr, rr = () => {
	if (!V) {
		V = new (window.AudioContext ?? window.webkitAudioContext)(), U = V.createDynamicsCompressor(), U.threshold.value = -14, U.connect(V.destination);
		let e = V.sampleRate * 1.1, t = V.createBuffer(2, e, V.sampleRate);
		for (let n = 0; n < 2; n++) {
			let r = t.getChannelData(n);
			for (let t = 0; t < e; t++) r[t] = (Math.random() * 2 - 1) * Math.exp(-t / V.sampleRate * 5.2) * Math.min(1, t / 900);
		}
		nr = V.createConvolver(), nr.buffer = t, nr.connect(U);
	}
	return V.resume(), V;
};
async function ir(e = "") {
	return H ??= oe(e + "world/horn.wav?v=2").then((e) => e.arrayBuffer()).then((e) => rr().decodeAudioData(e)).catch((e) => {
		throw H = null, e;
	});
}
function ar(e = "", { room: t = .12, inside: n = !1 } = {}) {
	let r = rr(), i = !1, a = () => {
		i = !0;
	};
	ir(e).then((e) => {
		if (i && performance.now() - o > 600) return;
		let s = r.createGain(), c = r.createBiquadFilter(), l = r.createGain(), u = r.createBufferSource(), d = r.currentTime;
		c.type = "lowpass", c.frequency.value = n ? 1700 : 9e3, l.gain.value = t, u.buffer = e, u.loop = !0, u.loopStart = B.from_, u.loopEnd = B.to, s.gain.value = n ? .55 : .85, u.connect(c).connect(s).connect(U), s.connect(l).connect(nr), u.start(d), a = () => {
			let t = Math.max(r.currentTime, d + .09), n = r.createBufferSource(), i = r.createGain();
			n.buffer = e, i.gain.setValueAtTime(0, t), i.gain.linearRampToValueAtTime(s.gain.value, t + .02), n.connect(i).connect(c), c.connect(i.context.createGain()), i.disconnect(), i.connect(U), i.connect(l), s.gain.setValueAtTime(s.gain.value, t), s.gain.linearRampToValueAtTime(0, t + .025), n.start(t, B.tail), u.stop(t + .04);
		}, i && a();
	}).catch(() => {});
	let o = performance.now();
	return () => {
		i || (i = !0, a());
	};
}
// site3d/drive/sound.js
var or = (e, t, n) => {
	let r = e.createBuffer(2, e.sampleRate * t, e.sampleRate);
	for (let t = 0; t < 2; t++) n(r.getChannelData(t), e.sampleRate);
	return r;
}, W = (e, t) => {
	for (let n = 0; n < t; n++) {
		let r = n / t;
		e[n] = e[n] * r + e[e.length - t + n] * (1 - r);
	}
};
function sr(e, t, n = "") {
	let r = new (window.AudioContext ?? window.webkitAudioContext)(), i = r.createGain(), a = r.createDynamicsCompressor();
	i.gain.value = 0, i.connect(a).connect(r.destination);
	let o = r.createBiquadFilter();
	o.type = "lowpass", o.frequency.value = 14e3, o.connect(i);
	let s = or(r, 4, (e) => {
		for (let t = 0; t < e.length; t++) e[t] = Math.random() * 2 - 1;
		W(e, 4e3);
	}), c = or(r, 6, (e) => {
		let t = 0;
		for (let n = 0; n < e.length; n++) t = (t + .02 * (Math.random() * 2 - 1)) / 1.02, e[n] = t * 3.5;
		W(e, 9e3);
	}), l = or(r, 5, (e, t) => {
		for (let n = 0; n < 5200; n++) {
			let n = Math.floor(Math.random() * (e.length - 900)), r = 900 + Math.random() * 5200, i = Math.random() ** 3 * .5, a = 60 + Math.random() * 500;
			for (let o = 0; o < a; o++) e[n + o] += Math.sin(o / t * r * 6.283) * i * Math.exp(-o / a * 6);
		}
	}), u = or(r, 5, (e, t) => {
		for (let n = 0; n < 1500; n++) {
			let n = Math.floor(Math.random() * (e.length - 2600)), r = 130 + Math.random() * 420, i = Math.random() ** 2.5 * .7, a = 500 + Math.random() * 1600;
			for (let o = 0; o < a; o++) e[n + o] += (Math.sin(o / t * r * 6.283) * .8 + (Math.random() - .5) * .7 * Math.exp(-o / 90)) * i * Math.exp(-o / a * 7);
		}
	}), d = (e, t, n, i, a = o) => {
		let s = r.createBufferSource(), c = r.createBiquadFilter(), l = r.createGain();
		return s.buffer = e, s.loop = !0, c.type = t, c.frequency.value = n, c.Q.value = i, l.gain.value = 0, s.connect(c).connect(l).connect(a), s.start(0, Math.random() * 3), {
			g: l.gain,
			f: c.frequency,
			s
		};
	}, f = /* @__PURE__ */ new Float32Array(40), p = /* @__PURE__ */ new Float32Array(40);
	for (let e = 1; e < 40; e++) {
		let t = e % 3 == 0;
		p[e] = (t ? 1 / (e / 3) ** .95 : .16 / e ** .7) * (.8 + .4 * Math.abs(Math.sin(e * 7.1))), f[e] = p[e] * Math.sin(e * 3.3) * .5;
	}
	let m = r.createPeriodicWave(f, p), h = r.createBiquadFilter(), g = r.createGain(), _ = r.createBiquadFilter(), v = [0, 5].map((e) => {
		let t = r.createOscillator();
		return t.setPeriodicWave(m), t.frequency.value = 7, t.detune.value = e, t.connect(h), t.start(), t;
	});
	h.type = "lowpass", h.frequency.value = 400, h.Q.value = .7, _.type = "peaking", _.frequency.value = 95, _.gain.value = 7, _.Q.value = 1.1, g.gain.value = 0, h.connect(_).connect(g).connect(i);
	let y = d(s, "bandpass", 420, 1.2, i), b = {
		tyre: d(c, "lowpass", 420, .5),
		hiss: d(s, "highpass", 2600, .4),
		wind: d(c, "bandpass", 480, .6),
		rain: d(s, "bandpass", 5200, .35),
		drops: d(l, "highpass", 700, .3),
		roof: d(u, "lowpass", 1600, .4, i),
		city: d(c, "bandpass", 210, .5),
		sea: d(s, "lowpass", 700, .3)
	}, x = !1, S = 0, C = 4, w = null;
	ir(n).then((e) => {
		w = e;
	}).catch(() => {});
	let ee = () => {
		if (!x || !w || e !== "city") return;
		let t = 1 + Math.floor(Math.random() * 3), n = [
			.82,
			.94,
			1.06,
			1.22,
			1.35
		][Math.floor(Math.random() * 5)], i = .03 + Math.random() * .06, a = r.createBiquadFilter(), s = r.createStereoPanner();
		a.type = "lowpass", a.frequency.value = 1300 + Math.random() * 1600, s.pan.value = Math.random() * 1.6 - .8, a.connect(s).connect(o);
		let c = r.currentTime + .02;
		for (let e = 0; e < t; e++) {
			let e = .1 + Math.random() * .3, t = r.createBufferSource(), o = r.createGain();
			t.buffer = w, t.playbackRate.value = n, o.gain.setValueAtTime(i, c), o.gain.setValueAtTime(i, c + e), o.gain.linearRampToValueAtTime(0, c + e + .05), t.connect(o).connect(a), t.start(c, 0), t.stop(c + e + .06), c += e + .14;
		}
	}, te = [1180, 1540].map((e) => d(s, "bandpass", e, 26, i)), ne = d(c, "highpass", 300, .5, i), T = r.createOscillator(), re = r.createGain();
	T.type = "sine", T.frequency.value = 3e3, re.gain.value = 0, T.connect(re).connect(i), T.start();
	let E = !1, D = 0, O = (e) => {
		let t = r.createBufferSource(), n = r.createBiquadFilter(), a = r.createGain(), o = r.currentTime;
		t.buffer = s, n.type = "bandpass", n.frequency.value = e ? 2300 : 1700, n.Q.value = 6, a.gain.setValueAtTime(.5, o), a.gain.exponentialRampToValueAtTime(.001, o + .035), t.connect(n).connect(a).connect(i), t.start(o, Math.random()), t.stop(o + .04);
	}, k = (e, t, n = .12) => e.setTargetAtTime(t, r.currentTime, n);
	return {
		get on() {
			return x;
		},
		async set(e) {
			x = e, e && await r.resume(), k(i.gain, e ? .85 : 0, .25);
		},
		step(e, { rpm: n, load: r, speed: i, inside: a, squeal: s = 0, edge: c = 0, blink: l = 0 }) {
			if (!x) return;
			for (let [e, t] of te.entries()) k(t.g, s * (a ? .35 : .8) * (e ? .6 : 1), .05), k(t.f, (e ? 1540 : 1180) * (.94 + .12 * s + .02 * Math.sin(S * 31)), .05);
			if (k(ne.g, c * .5, .04), D += (r * Math.min(1, n / 2600) - D) * Math.min(1, e * (r > D ? 1.8 : 4)), k(T.frequency, 2600 + D * 4200, .1), k(re.gain, D * D * .006 * (a ? .4 : 1), .1), l) {
				let e = S * 1.45 % 1 < .5;
				e !== E && (E = e, a || i < 9) && O(e);
			}
			S += e;
			let u = n / 120, d = Math.min(1, i / 28), f = +!!a;
			for (let e of v) k(e.frequency, u * (1 + .003 * Math.sin(S * 9)), .05);
			k(h.frequency, 240 + n * .16 + r * 900 - f * 120, .1), k(g.gain, (.085 + .11 * r + 18e-6 * n) * (f ? .8 : 1), .1), k(y.g, r * .05 * (f ? .5 : 1)), k(y.f, 260 + n * .12), k(o.frequency, f ? 1500 : 14e3, .2);
			let p = +!!t.rain;
			k(b.tyre.g, d * (f ? .75 : .42)), k(b.tyre.f, 160 + d * 420), k(b.hiss.g, p * d * .055 * (f ? .5 : 1)), k(b.wind.g, d * d * (.5 + (t.wind ?? 0) * .5) + (t.wind ?? 0) * .1 * (1 + .6 * Math.sin(S * .5))), k(b.wind.f, 300 + d * 520), k(b.rain.g, (t.rain ?? 0) * .04), k(b.drops.g, (t.rain ?? 0) * (f ? .1 : .2)), k(b.roof.g, (t.rain ?? 0) * f * .34), k(b.city.g, (t.city ?? 0) * .5);
			let m = .5 + .5 * Math.sin(S * .55) * Math.sin(S * .23 + 1);
			k(b.sea.g, (t.sea ?? 0) * (.03 + .1 * m * m), .4), k(b.sea.f, 500 + 900 * m, .4), S > C && (C = S + 3 + Math.random() * 7, ee());
		},
		close() {
			k(i.gain, 0, .06), setTimeout(() => r.close(), 350);
		}
	};
}
// site3d/drive/wheel.js
var G = C.clamp, K = C.damp, cr = 2.651, lr = 1310, ur = 71064;
function dr(e) {
	let t = {
		gas: 0,
		brake: 0,
		hand: 0,
		left: 0,
		right: 0,
		wheel: null
	}, n = {
		own: !1,
		y: 0,
		yaw: 0,
		slip: 0,
		steer: 0,
		front: 0,
		side: 0,
		brake: 0,
		squeal: 0,
		edge: 0,
		soft: !1,
		idle: 0,
		reverse: !1,
		easy: !0,
		lane: 0,
		vy: 0,
		hold: 0
	}, r = e.mine ?? [{ y: 0 }], i = Math.max(0, r.findIndex((e) => e.y === 0)), a = () => r.reduce((e, t, i) => Math.abs(t.y - n.y) < Math.abs(r[e].y - n.y) ? i : e, 0);
	n.lane = i;
	let o = 0;
	return {
		inp: t,
		s: n,
		take(e = 0) {
			n.own || (n.own = !0, n.idle = 0, n.hold = Math.max(0, e), n.lane = a());
		},
		mode(e) {
			n.easy = e, n.lane = a(), n.vy = 0, t.wheel = null, t.left = t.right = 0;
		},
		give() {
			n.own = !1, n.lane = i, Object.assign(t, {
				gas: 0,
				brake: 0,
				hand: 0,
				left: 0,
				right: 0,
				wheel: null
			});
		},
		step(i, a, s, { calm: c = 99, most: l = 99, lat: u = 0 } = {}) {
			let d = n.own && n.easy, f = d ? 0 : t.wheel ?? t.right - t.left, p = Math.abs(f) > .01 ? 3.4 : 5.5;
			if (n.steer = t.wheel === null ? n.steer + G(f - n.steer, -p * i, p * i) : K(n.steer, f, 14, i), n.edge = K(n.edge, 0, 8, i), n.soft = !1, !n.own) {
				let e = K(n.y, 0, .8, i), t = Math.max(3, Math.abs(a));
				return n.yaw = K(n.yaw, G((n.y - e) / Math.max(i, .001) / t, -.2, .2), 5, i), n.y = e, n.slip = K(n.slip, 0, 4, i), n.front = K(n.front, 0, 6, i), n.side = 0, n.brake = 0, n.squeal = 0, null;
			}
			let m = Math.abs(a), h = e.wet ? 6.6 : 8.6, g = Math.min(.55, Math.atan(5.4 * cr / Math.max(1, a * a)));
			n.front = n.steer * g;
			let _ = 0, v = e.top ?? 28;
			t.gas > 0 && a < 0 ? _ += 4 : t.gas > 0 && (_ += t.gas * Math.min(3.5, ur / lr / Math.max(2, a)) * G((v - a) / 2.5, 0, 1)), _ -= Math.sign(a) * Math.min(m * 4, .16 + 3e-4 * a * a + (t.gas ? 0 : .22));
			let y = t.brake * h * .92 + t.hand * h * .5;
			if (n.brake = t.brake || t.hand ? 1 : 0, a < .15 && t.brake > 0 ? (o += i) > .45 && (n.reverse = !0) : t.brake === 0 && (o = 0), t.gas > 0 && (n.reverse = !1), n.reverse && t.brake > 0 && !t.hand && (_ = a > -3.2 ? -1.7 : 0, y = 0, n.brake = 0), n.reverse && t.gas === 0 && t.brake === 0 && a < 0 && (_ = Math.min(2.4, -a / Math.max(i, .001))), d && !t.gas && !t.brake && !t.hand && !n.reverse && a > -.05) {
				let e = Math.min(n.hold, c);
				s && s.gap < 70 && (e = Math.min(e, Math.max(0, s.speed + (s.gap - 4 - m * .6) * .35))), _ = G((e - a) * 1.1, -4.6, 1.7), n.brake = +(_ < -1.1);
			}
			let b = a + _ * i;
			if (y && (b = Math.abs(b) < y * i ? 0 : b - Math.sign(b) * y * i), s && b > 0) {
				let e = Math.max(0, s.gap - 1.9), t = Math.max(0, s.speed) + Math.sqrt(15 * e) * (s.speed < 0 ? .75 : 1);
				b > t && (a > t + .4 ? (b = Math.max(t, a - 9.5 * i), n.brake = 1) : b = t, n.soft = !0), s.gap < 1.1 && (b = Math.min(b, Math.max(0, s.speed)));
			}
			b > l && (a > l + .4 ? (b = Math.max(l, a - 6.5 * i), n.brake = 1) : b = l, n.hold = Math.min(n.hold, Math.max(b, l)));
			let x = G((Math.abs(u) - 4.4) * .4, 0, .8);
			if (t.gas ? n.hold = Math.max(4.2, b) : (t.brake || t.hand) && (n.hold = Math.max(0, b < .6 ? 0 : b)), d) {
				let t = r[n.lane].y - n.y, a = Math.min(2.5, m * .32), o = n.yaw;
				n.vy += G(G(t * 1.25, -a, a) - n.vy, -3.4 * i, 3.4 * i), n.y += n.vy * i * Math.min(1, m), n.yaw = K(n.yaw, -Math.asin(G(n.vy / Math.max(m, 4), -.3, .3)), 14, i);
				let s = i ? (n.yaw - o) / i : 0;
				return n.front = K(n.front, Math.atan(cr * s / Math.max(m, 3)), 9, i), n.steer = K(n.steer, G(n.front / g * .8, -1, 1), 9, i), n.side = m * s, n.slip = K(n.slip, G(n.side * .0045, -.03, .03), 4.5, i), n.squeal = Math.max(x, y > h * .8 && m > 7 ? .35 : 0) * (e.wet ? .25 : 1), b;
			}
			let S = b / cr * Math.tan(n.front);
			n.yaw += S * i, Math.abs(f) < .02 && (n.yaw = K(n.yaw, 0, 1.9 * Math.min(1, m / 5), i)), n.yaw = G(n.yaw, -.42, .42), n.side = b * S, n.slip = K(n.slip, t.hand && m > 4 ? G(n.steer * .34 + (Math.abs(n.steer) < .05 ? .02 : 0), -.34, .34) * Math.min(1, m / 11) : G(n.side * .0045, -.03, .03), t.hand ? 3.2 : 4.5, i), n.y -= b * Math.sin(n.yaw) * i, Math.abs(u) > 3.4 && (n.y += Math.sign(u) * (Math.abs(u) - 3.4) * .28 * i);
			let [C, w] = e.room;
			if (s && s.right < s.left && (C = Math.max(C, Math.min(s.right, n.y + 2 * i)), w = Math.min(w, Math.max(s.left, n.y - 2 * i))), n.y > w || n.y < C) {
				let e = n.y > w ? -1 : 1;
				n.y = G(n.y, C, w), n.yaw * e < 0 && (n.yaw = K(n.yaw, 0, 7, i)), n.edge = Math.min(1, m / 8), b > 0 && (b -= Math.min(b, 1.6 * i));
			}
			return n.squeal = G((t.hand && m > 3 ? .8 : 0) + (y > h * .8 && m > 7 ? .35 : 0) + (Math.abs(n.side + u) - 4.4) * .5, 0, 1) * (e.wet ? .25 : 1), b;
		}
	};
}
// site3d/drive/drive.js
var ei = [
	4.15,
	2.37,
	1.56,
	1.16,
	.86,
	.69
].map((e) => e * 3.87 / (2 * Math.PI * .316) * 60), ti = C.damp, q = C.clamp;
async function ni(e, t) {
	let n = await createImageBitmap(await oe(e)), r = new OffscreenCanvas(256, n.height).getContext("2d", { willReadFrequently: !0 });
	r.drawImage(n, 0, 0, 256, n.height);
	let [i, a] = t.road, o = (e) => (1 - (e - i) / (a - i)) * n.height, s = Math.round(o(1)), c = Math.max(1, Math.round(o(-1)) - s), l = r.getImageData(0, s, 256, c).data, u = /* @__PURE__ */ new Float32Array(256);
	for (let e = 0; e < 256; e++) {
		let t = 0;
		for (let n = 0; n < c; n++) {
			let r = (n * 256 + e) * 4;
			t += l[r] ** 2 + l[r + 1] ** 2 + l[r + 2] ** 2;
		}
		u[e] = t;
	}
	let d = u.reduce((e, t) => e + t, 0) / 256 || 1;
	return (e) => {
		let n = e / t.L % 1 * 256, r = Math.floor(n), i = n - r;
		return (u[r % 256] * (1 - i) + u[(r + 1) % 256] * i) / d;
	};
}
async function ri(e, t, { onProgress: n = () => {} } = {}) {
	let r = le[t], { gl: i, scene: a, cam: o, ctl: s, eye: c, body: l, parts: u, hinges: d, wheels: f, PASS: p, lite: m, base: h, pm: g } = e, _ = (e) => `${h}world/${e}?v=6`, y = 0, x = (e) => e.then((e) => (n(++y / 6), e)), [S, C, ee, te, E, D, O, k] = await Promise.all([
		x(ae(_(t + ".json"))),
		x(se(new T().setMeshoptDecoder(re), _(t + ".glb"))),
		x(de(_((r.sheet ?? t) + "-sheet.webp"), {
			color: !0,
			flip: !1,
			aniso: m ? 4 : 12
		})),
		de(_(t + "-road.webp"), { repeat: !0 }),
		x(de(_("tar.webp"), {
			color: !0,
			repeat: "both",
			aniso: m ? 6 : 16
		})),
		x(de(_("tar-n.webp"), {
			repeat: "both",
			aniso: 4
		})),
		r.sky ? x(se(new ne(), _(r.sky + ".hdr"))) : null,
		r.lanesUsed ? se(new T().setMeshoptDecoder(re), _(m ? "traffic-lite.glb" : "traffic.glb")) : null
	]), [A, oe, j] = await Promise.all([
		ni(_(t + "-road.webp"), S),
		(async () => (S.set && (S.trees = await ae(_(`plants-${S.set}.json`))), Promise.all(Object.entries(S.plants ?? {}).filter(([e, t]) => t.length && S.trees[e]).map(async ([e, n]) => [
			e,
			n,
			await de(_(`${S.trees[e].file ?? `${t}-${e}`}.webp`), { aniso: 4 })
		]))))(),
		r.ring ? Promise.all([de(_(r.ring + "-ring.webp"), {
			repeat: !0,
			aniso: 2
		}), ae(_(r.ring + "-ring.json"))]).then(([e, t]) => Object.assign(e, { facts: t })) : null
	]), M = {
		day: -5.5505,
		dubai: -5.5505,
		dusk: -2.0249,
		coast: -2.0249,
		noon: -3.1416
	}[S.set ?? t];
	O && (O.mapping = 300, O.wrapS = w, O.generateMipmaps = !0, O.minFilter = v, O.needsUpdate = !0);
	let N = ue(r, O), P = !!O, F = {
		sky: et(N, P, r.ridge, j && {
			tex: j,
			...j.facts,
			power: r.ringPower
		}),
		walls: tt(N, P, C, ee, S, r.sea?.lake ? r.sea.level : void 0),
		road: dt(N, P, r, S, te, {
			color: E,
			normal: D
		})
	}, I = [F.road.m];
	a.add(F.sky, F.walls.g, F.road.m);
	let L = [];
	for (let [e, t, n] of oe) {
		let i = [];
		for (let e = 0; e < 3; e++) for (let n of t) (n[6] === void 0 || n[6] === e) && i.push([n[0] + e * S.L, ...n.slice(1)]);
		let o = ut(N, P, i, {
			...S.trees[e],
			wind: r.wind?.[e] ?? 1,
			...M !== void 0 && r.sun ? { turn: (r.skyTurn ?? 0) - M } : {}
		}, n, S.L * 3, -S.L - 34, S);
		a.add(o), L.push(o);
	}
	if (S.mist?.length) {
		let e = rt(N, P, S.mist, S.L);
		a.add(e), L.push(e);
	}
	if (r.ground) {
		let e = lt(N, P, r.ground);
		a.add(e), L.push(e), I.push(e);
	}
	if (r.salt) {
		let e = at(N, P, r.salt, r.sun);
		a.add(e), L.push(e), I.push(e);
	}
	if (r.sea) {
		let e = it(N, P, r.sea, r.sun);
		a.add(e), L.push(e), I.push(e);
	}
	if (S.glow.length) {
		let e = ct(N, P, S, r.glow ?? 1);
		a.add(e), L.push(e);
	}
	if (r.rain) for (let e of [en(N, r, m), tn(N, r)]) a.add(e), L.push(e), I.push(e);
	let R = k ? tr(N, P, k, m ? r.lanesUsed.map((e) => [
		...e.slice(0, 3),
		Math.ceil(e[3] * .6),
		...e.slice(4)
	]) : r.lanesUsed, r, 2) : null;
	R && a.add(R.group);
	let nt = {
		env: a.environment,
		bg: a.background,
		exp: i.toneMappingExposure,
		turn: a.environmentRotation.y,
		speed: e.want.speed,
		near: o.near,
		far: o.far,
		max: s.maxDistance
	};
	e.floor.visible = !1, e.road.visible = !1, a.background = null, i.toneMappingExposure = r.exposure, a.environmentRotation.set(0, 0, 0), o.far = 1200, R && (R.group.visible = !1), l.visible = !1, e.shadow.visible = !1;
	for (let e of Object.values(u)) e[0].visible = !1;
	for (let e of I) e.visible = e === F.road.m || !!e.material.uniforms.uDeep;
	N.uFog.value.w = 4e4, F.walls.move(0, o), F.walls.copies.forEach((e) => {
		e.visible = !0;
	});
	let ot = g.fromScene(a, 0, .1, 1200, {
		size: 256,
		position: new b(0, 1.1, 0)
	}), st = e.site.capture(a, new b(0, 1.1, 0), m ? 1024 : 2048);
	for (let e of I) e.visible = !0;
	l.visible = !0, e.shadow.visible = !0;
	for (let e of Object.values(u)) e[0].visible = !0;
	N.uFog.value.w = r.skyMax ?? 60, ce.uSharp.value = st.texture, ce.uSharpOn.value = 2, ce.uSharpAt.value.set(0, 1, 1.1, m ? 1024 : 2048), ce.uFloorR.value = 26, ce.uFlake.value = r.night > .4 ? .35 : .8, a.environment = ot.texture, a.environmentIntensity = r.env ?? 1;
	let z = r.wet ? nn(i, a, N, m) : null;
	z && (F.road.u.uMirror.value = z.rt.texture, F.road.u.uMirrorM.value = z.M, F.road.u.uMirrorOn.value = 1);
	let ln = null;
	r.sun && (ln = rn(i, a, r.sun.dir, [
		F.sky,
		F.walls.g,
		F.road.m,
		...L,
		e.shadow,
		e.floor,
		...R ? [R.group] : []
	]), F.road.u.uShade.value = ln.rt.depthTexture, F.road.u.uShadeM.value.copy(ln.m));
	let un = null;
	r.strip && (un = an(i, a, {
		sky: F.sky,
		walls: F.walls
	}, N, S, r.strip.high, I, r.strip.far), p.uStrip.value = un.texture, p.uStripBox.value.set(S.L, r.strip.high, -r.strip.left, r.strip.right), p.uLampRow.value.set(...r.lampRow ?? [
		8,
		32,
		0,
		0
	]), p.uLampTint.value.set(...r.lampTint ?? [
		0,
		0,
		0
	]), p.uPass.value = 1), R && (R.group.visible = !0), e.want.speed = r.speeds[2], e.want.lamps = r.head ?? 0, e.now.speed < 1 && (e.now.speed = r.speeds[1] * .6);
	let dn = 0, er = 1, B = 40 + S.L * 3, V = 0, H = 0, U = "follow", nr = !0, rr = 0, ir = 0, or = 0, W = !1, G = !1, K = 0, cr = 0, lr = 0, ur = -1, ri = null, ii = null, ai = 0, oi = !1, J = new b(), si = new b(), Y = dr(r), X = Y.s, ci = r.mine, Z = null, li = !1, ui = 0, di = !1, ea = 0, ta = "", na = -9, ra = 0, ia = !1, aa = 0, oa = 0, sa = (e) => {
		ta = e, na = V;
	}, ca = (e, t) => {
		K !== e && (ui = V), K = e, li = !!t, di = !1;
	}, la = {
		follow: r.follow,
		far: {
			at: [
				-10.6,
				3.35,
				r.follow.at[2] * .8
			],
			to: [
				3.4,
				.85,
				r.follow.to[2]
			],
			fov: 42
		},
		bonnet: {
			at: [
				.7,
				1.235,
				0
			],
			to: [
				9,
				.84,
				0
			],
			fov: 58,
			fix: 1
		},
		wheel: {
			at: [
				-.62,
				.5,
				1.6
			],
			to: [
				1.42,
				.36,
				.86
			],
			fov: 50,
			fix: 1
		},
		side: {
			at: [
				.4,
				.92,
				6.3
			],
			to: [
				.1,
				.72,
				0
			],
			fov: 38
		},
		front: {
			at: [
				6.4,
				1.05,
				2.3
			],
			to: [
				-.3,
				.74,
				-.1
			],
			fov: 36
		},
		top: r.above ?? {
			at: [
				-3.6,
				15,
				.01
			],
			to: [
				3.6,
				0,
				0
			],
			fov: 46
		},
		film: r.follow,
		look: {
			at: [
				4.9,
				1.3,
				-1
			],
			to: [
				-6,
				1,
				.3
			],
			fov: 48
		}
	}, ua = [
		(e) => ({
			at: [
				5.4 - e * 1.2,
				.44 + e * .12,
				2.5 - e * 1.1
			],
			to: [
				.6,
				.62,
				0
			],
			fov: 34
		}),
		(e) => ({
			at: [
				-1.6 + e * 3.4,
				.62,
				3.7
			],
			to: [
				-.4 + e * 1.1,
				.6,
				0
			],
			fov: 40
		}),
		(e) => ({
			at: [
				-3.6 - e,
				.42,
				1.9 - e * .5
			],
			to: [
				.6,
				.66,
				.2
			],
			fov: 36
		}),
		(e) => ({
			at: [
				1.85,
				.62,
				2.05 - e * .3
			],
			to: [
				1.3 - e * .2,
				.42,
				.8
			],
			fov: 34
		}),
		(e) => ({
			at: [
				-8.5 + e * 3,
				6.5 - e * 2.4,
				3.2
			],
			to: [
				2.5,
				.3,
				0
			],
			fov: 38
		}),
		(e) => ({
			at: [
				3.4 - e * .4,
				.98 + e * .1,
				-1.9
			],
			to: [
				1.4,
				.74,
				-.3
			],
			fov: 34
		})
	], da = 4.2, { curve: eo, fill: to } = ie(r, t, S.L * 3);
	to(N.uWay.value, B);
	let no = (e) => {
		let t = 99;
		for (let n = 0; n <= 80; n += 5) t = Math.min(t, Math.sqrt(e / Math.max(1e-5, 2 * Math.abs(eo(B + n))) + 2 * (e > 4 ? 5 : 1.5) * n));
		return t;
	}, ro = !1, io = (t) => {
		let n = la[G && !W ? "look" : U], r = t;
		if (U === "film" && !G) {
			let e = Math.floor(V / da);
			n = ua[e % ua.length](V / da - e), e !== ur && (ur = e, r = !0);
		}
		let i = Math.max(1, 1.02 / o.aspect), a = n.fix ? 1 : U === "side" ? i * .92 : 1 + (i - 1) * .52;
		if (J.set(...n.at).sub(si.set(...n.to)).multiplyScalar(a).add(si), n.fix) J.y += Math.sin(V * 31) * .0011 * Math.min(1, e.now.speed / 12) + ai * (Math.random() - .5) * .02;
		else {
			if ((U === "follow" || U === "far") && !G) {
				si.z += q(H * 46, -.75, .75);
				let e = Math.cos(cr), t = Math.sin(cr), n = J.x, r = J.z;
				J.x = n * e - r * t, J.z = n * t + r * e, J.z += lr, J.x -= q(X.own ? ns : 0, 0, 40) * .018;
			}
			J.y += Math.sin(V * .7) * .012;
		}
		let c = Math.min(88, n.fov * (1 + (i - 1) * (n.fix ? .42 : .3)) + (X.own && !n.fix ? q((e.now.speed - 12) * .22, 0, 6) : 0));
		if (r || n.fix || U === "film") o.position.copy(J), s.target.copy(si), o.fov = c;
		else {
			let e = 1 - Math.exp(-(X.own ? 6.5 : 2.6) * or);
			o.position.lerp(J, e), s.target.lerp(si, e), o.fov += (c - o.fov) * e;
		}
		o.updateProjectionMatrix();
	}, ao = () => {
		ia = !0, !W && U !== "bonnet" && (nr = !1);
	}, oo = () => {
		ia = !1, ra = V;
	};
	s.addEventListener("start", ao), s.addEventListener("end", oo), Object.assign(s, {
		minDistance: .2,
		maxDistance: 24,
		maxPolarAngle: 1.62,
		minPolarAngle: .05
	}), c.jump("outside"), io(!0), s.update();
	let Q = {
		worst: 0,
		good: 0,
		level: 0
	}, so = on(i, a, N, F, m);
	p.uBack.value = so.rt.texture, p.uBackM.value.copy(so.M);
	let co = 0, $ = null, lo = cn(N, r);
	a.add(lo), L.push(lo);
	let uo = L.filter((e) => e.renderOrder === 7), es = 0, ts = 900, ns = 0, rs = 0, is = null, as = 0, os = {
		place: r,
		name: t,
		get gear() {
			return es + 1;
		},
		get rpm() {
			return ts;
		},
		get sound() {
			return !!is?.on;
		},
		async listen(e) {
			return e && (is ??= sr(t, r.sound ?? {}, h)), await is?.set(e), !!is?.on;
		},
		get speed() {
			return e.now.speed * 3.6;
		},
		get view() {
			return U;
		},
		get level() {
			return Q.level;
		},
		get go() {
			return B;
		},
		set go(e) {
			B = e;
		},
		async look(t) {
			if (ur = -1, t === "driver" || t === "rear") {
				await Promise.all([e.fetchKit("cabin"), e.fetchKit("bay")]), W = !0, U = t, c.jump(t);
				return;
			}
			let n = W;
			W = !1, U = t, nr = !0, n && (c.jump("outside"), Object.assign(s, {
				minDistance: .2,
				maxDistance: 24,
				maxPolarAngle: 1.62,
				minPolarAngle: .05,
				rotateSpeed: .7,
				enabled: !0
			})), o.near = t === "bonnet" || t === "wheel" ? .05 : .1, io(!0);
		},
		pace(t) {
			X.own && (X.own = !1, Y.give(), e.want.speed = q(e.now.speed, r.speeds[1], r.speeds.at(-1)));
			let n = r.speeds.reduce((t, n, i) => Math.abs(n - e.want.speed) < Math.abs(r.speeds[t] - e.want.speed) ? i : t, 0);
			return e.want.speed = r.speeds[q(n + t, 0, r.speeds.length - 1)], [e.want.speed > r.speeds[0], e.want.speed < r.speeds.at(-1)];
		},
		get own() {
			return X.own;
		},
		get others() {
			return R?.all;
		},
		get state() {
			return {
				...X,
				blink: K,
				back: G,
				says: V - na < 1.6 ? ta : "",
				limit: r.limit,
				ran: aa,
				best: oa * 3.6,
				passed: R?.passed ?? 0,
				oncoming: !!ci[X.lane]?.oncoming,
				waiting: !!Z,
				lanes: ci.length,
				lamps: e.want.lamps,
				high: oi,
				gap: ri?.gap,
				lit: e.signal,
				reverse: e.now.speed < -.05
			};
		},
		press(t, n) {
			if (t === "wheel") {
				if (X.easy) return;
				Y.inp.wheel = n, n !== null && Y.take(e.now.speed);
			} else X.easy && (t === "left" || t === "right") ? n && this.change(t === "left" ? -1 : 1) : (Y.inp[t] = n, n && Y.take(e.now.speed));
		},
		mode(e) {
			Z = null, li && ca(0), Y.mode(e);
		},
		change(t) {
			Y.take(e.now.speed);
			let n = X.lane + t;
			return ci[n] ? e.now.speed < 1.5 ? (sa("slow"), !1) : (Z = {
				d: t,
				to: n,
				since: V
			}, ca(t, !0), !0) : (sa("edge"), !1);
		},
		flash() {
			ea = .85, R?.hear(X.y);
		},
		lookBack(e) {
			G !== e && (G = e, W ? (s.target.copy(o.position).add(J.set(e ? -.05 : .049, -.004, e ? -.012 : 0)), e || c.jump(U)) : (nr = !0, io(!0)));
		},
		signal(e) {
			return ca(K === e ? 0 : e), K;
		},
		lights() {
			let t = oi ? 0 : e.want.lamps > .1 ? 2 : 1;
			return oi = t === 2, e.want.lamps = +!!t, t;
		},
		horn(e) {
			e && !ii ? (ii = ar(h, {
				room: {
					city: .22,
					hills: .34,
					coast: .06,
					dubai: .08
				}[t] ?? .1,
				inside: c.inside
			}), R?.hear(X.y)) : !e && ii && (ii(), ii = null);
		},
		step(t, n) {
			let i = e.now.speed;
			if (V += t, ea = Math.max(0, ea - t), s.touches.ONE = X.easy && !W ? null : 0, aa += X.own ? Math.abs(i) * t : 0, X.own && (oa = Math.max(oa, i)), Z) {
				let e = R?.clear(ci[Z.to], i) ?? "";
				e ? V - Z.since > (ci[Z.to].oncoming ? 15 : 6) ? (Z = null, li && ca(0)) : sa(e) : (X.lane = Z.to, Z = null);
			} else li && Math.abs(X.y - ci[X.lane].y) < .22 && Math.abs(X.vy) < .3 && ca(0);
			if (X.easy && X.own && !Z && ci[X.lane].oncoming && Math.abs(X.y - ci[X.lane].y) < 2.4 && ri?.speed < 0 && ri.gap < Math.max(30, (i - ri.speed) * 3.3)) {
				let e = X.lane && !ci[X.lane - 1].oncoming ? -1 : 1;
				ci[X.lane + e] && (Z = {
					d: e,
					to: X.lane + e,
					since: V
				}, ca(e, !0), sa("back"));
			}
			X.easy || K !== 1 && K !== -1 || (X.steer * K > .1 ? di = !0 : di && X.steer * K < .03 && ca(0)), !nr && !ia && !W && X.own && i > 2 && V - ra > 2.4 && (nr = !0);
			let f = 2 * H * i * Math.abs(i), h = Y.step(t, i, ri, {
				calm: no(2.3),
				most: no(r.wet ? 4.6 : 6.2),
				lat: f
			});
			if (h === null) {
				let n = no(2.1);
				ro = i > n + .25, i > n && (i = e.now.speed = Math.max(n, i - 3.2 * t));
			} else ro = !1;
			h !== null && (i = h, e.now.speed = e.want.speed = i);
			{
				let e = t ? (i - ns) / t : 0;
				ns = i, rs = ti(rs, X.own ? q(Y.inp.gas * .95 + .05, 0, 1) : q(e / 2 + i * .008, 0, 1), 5, t), as -= t;
				let n = Math.abs(i) * ei[es], r = X.own ? Y.inp.gas : 0;
				as < 0 && (es < 5 && n > (r > .5 ? 4900 : e > .4 ? 2500 : 1900) ? (es++, as = .55) : es > 0 && n < (r > .5 ? 2700 : 1180) && Math.abs(i) * ei[es - 1] < 5200 && (es--, as = .35)), ts = ti(ts, Math.min(6200, Math.max(850 + rs * (Math.abs(i) < 1 ? 1500 : 300), Math.abs(i) * ei[es])), as > .3 ? 11 : 7, t), ai = X.edge, is?.step(t, {
					rpm: ts,
					load: as > .3 ? rs * .3 : rs,
					speed: Math.abs(i),
					inside: c.inside,
					squeal: X.squeal,
					edge: X.edge,
					blink: K,
					reverse: i < -.05
				}), l.rotation.z = ti(l.rotation.z, q(e, -8, 4) * .0034, X.own ? 5 : 3, t);
			}
			B += i * t, H = ti(H, eo(B), 6, t), N.uGo.value = B % (S.L * 3), N.uTime.value = V % 3600, N.uRun.value = B % 2e4, dn += 2 * H * i * t * (r.ridge?.turn ?? 0), N.uTurned.value = dn, er = ti(er, A(B), 9, t), a.environmentIntensity = (r.env ?? 1) * (1 + (r.pulse ?? .5) * (er - 1)), N.uSpeed.value = i, to(N.uWay.value, B), p.uGoS.value = B % S.L, B < S.L && (B += S.L * 3);
			let g = X.yaw + X.slip;
			N.uMove.value.set(X.y, Math.cos(g), -Math.sin(g)), N.uSkyTurn.value = (r.skyTurn ?? 0) + g, a.environmentRotation.y = g, ce.uSharpAt.value.x = g, un && p.uStripBox.value.set(S.L, r.strip.high, -Math.max(1.6, r.strip.left - X.y), Math.max(1.6, r.strip.right + X.y)), cr = ti(cr, q(-X.yaw * .75 - X.slip * .8 - 2 * H * Math.max(0, i) * .34, -.4, .4), 3.2, t), lr = ti(lr, X.own ? -X.steer * .25 : 0, 3, t), F.walls.move(B % (S.L * 3), o), ri = R?.step(t, i, {
				bend: (e) => eo(B + e),
				me: X.y,
				manual: X.own,
				side: !W && Math.abs(o.position.z) > 2.2 ? o.position : null
			}) ?? null, lo.material.uniforms.uOn.value = c.inside ? 0 : e.now.lamps;
			let _ = X.brake || !X.own && (ro || e.want.speed < i - 1.2) ? 1 : 0, v = K && (V - ui) * 1.45 % 1 < .5, y = ea > 0 && ea * 5 % 1 > .4;
			e.signal = {
				stop: _,
				left: v && K !== 1 ? 1 : 0,
				right: v && K !== -1 ? 1 : 0,
				back: +(i < -.05)
			}, lo.material.uniforms.uTurn.value.set(e.signal.left, e.signal.right, e.signal.back), lo.material.uniforms.uBrake.value = F.road.u.uBrake.value = 1 + _ * 1.9, F.road.u.uHead.value = Math.max(e.now.lamps, +!!y) * (r.headPower ?? 1) * (oi || y ? 1.9 : 1), lo.dress(e.modern), y && (lo.material.uniforms.uOn.value = 1.6), F.road.u.uTail.value = Math.max(e.now.lamps, _ * .8) * (r.tail ?? 1);
			let b = Math.atan(5.302 * H) * 1.6 + X.front + Math.sin(V * .9) * .0016 * Math.min(1, i / 6);
			for (let e of ["FR", "FL"]) u[e][0].rotation.y = -b;
			if (d.Steer) {
				let t = d.Steer;
				t.now = b * 13, e.turn("Steer");
			}
			if (rr = ti(rr, q(2 * H * i * i, -7, 7) * .0078, 3.5, t), l.rotation.x = -rr - q(X.side, -6, 6) * .0052 + X.edge * (Math.random() - .5) * .006 + Math.sin(V * 5.1) * 7e-4 * Math.min(1, i / 8), l.rotation.z += Math.sin(V * 3.7) * 8e-5 * Math.min(1, i / 8), d.Wiper1 && r.rain) {
				ir = (ir + t * .62) % 1;
				let n = .5 - .5 * Math.cos(ir * 2 * Math.PI);
				d.Wiper1.now = n * 1.45, d.Wiper2.now = n * 1.35, e.turn("Wiper1"), e.turn("Wiper2");
			}
			if (c.inside && r.rain && !$ && d.Wiper1) {
				let e;
				l.traverse((t) => {
					t.isMesh && /Windscreen_Clear/.test(t.name || t.parent.name) && (e = t);
				}), e && ($ = sn(N, e, d), z && ($.material.uniforms.uWorld.value = z.rt.texture), e.add($), L.push($));
			}
			$ && ($.visible = c.inside, $.material.uniforms.uWipe.value = ir), or = t, !W && nr && !c.busy && io(!1);
			for (let e of L) e.material.uniforms.uInside && (e.material.uniforms.uInside.value = +!!c.inside);
			let x = e.kit();
			if (x && r.sweep) {
				let [e, t] = r.sweep, n = ((t - B) % e + e) % e, i = n > e / 2 ? n - e : n;
				x.U.uSweep.value.set(i + .2, .42, r.lampAt ?? 0, .55), x.U.uSweepColor.value.setRGB(1, .7, .42);
			}
			let C = W && co++ % (m ? 3 : 2) == 0;
			z && !C && z.render(o), p.uBackOn.value = +!!W, C && so.render($ ? [...uo, $] : uo, F.road.u);
			let w = document.hidden ? 0 : t * 1e3;
			if (w > 21 ? (Q.worst += w, Q.good = 0) : (Q.good += w, Q.good > 1200 && (Q.worst = 0)), Q.worst > 1100 && Q.level < 4) {
				if (Q.level++, Q.worst = 0, Q.level === 1) for (let t of e.outer) t.layers.disable(2);
				else e.share *= .84, z && (z.scale *= .85);
			}
		},
		stop() {
			is?.close(), ii?.(), ii = null, e.signal = null, p.uStripBox.value.z = -5, s.removeEventListener("start", ao), s.removeEventListener("end", oo), s.touches.ONE = 0;
			for (let e of [
				F.sky,
				F.walls.g,
				F.road.m,
				...L
			]) a.remove(e), e.traverse?.((e) => {
				e.material?.dispose?.();
			}), e.geometry?.dispose();
			C.scene.traverse((e) => e.geometry?.dispose()), R && (a.remove(R.group), R.close());
			for (let e of [
				ee,
				te,
				E,
				D,
				O,
				j,
				...oe.map((e) => e[2])
			]) e?.dispose();
			if (z?.close(), un?.dispose(), ln?.rt.dispose(), ot.dispose(), st.dispose(), p.uPass.value = 0, p.uBackOn.value = 0, p.uBack.value = null, so.close(), $?.removeFromParent(), p.uStrip.value = null, Q.level) {
				for (let t of e.outer) t.layers.enable(2);
				e.share = 1;
			}
			for (let e of ["FR", "FL"]) u[e][0].rotation.y = 0;
			for (let t of [
				"Steer",
				"Wiper1",
				"Wiper2"
			]) d[t] && (d[t].now = 0, e.turn(t));
			l.rotation.set(0, 0, 0);
			let t = e.kit();
			t && (t.U.uSweep.value.w = 0), a.environment = nt.env, a.environmentIntensity = 1, a.background = nt.bg, i.toneMappingExposure = nt.exp, a.environmentRotation.y = nt.turn, e.want.speed = 0, e.now.speed = 0, o.far = nt.far, o.near = nt.near, e.floor.visible = !0, c.jump("outside"), e.floor.visible = !e.site.room.visible, e.homeAgain();
		}
	};
	return await i.compileAsync(a, o).catch(() => {}), os;
}
export { le as PLACES, ri as start };
