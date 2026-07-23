rooms = {
    'Hall' : {
        'south': 'Kitchen',
        'west': 'Bedroom',
        'east':'Dining Room'
    },
    'Kitchen' : {
        'north': 'Hall',
        'west': 'Garage'
    },
    'Bedroom': {
        'east': 'Hall' 
    },
    'Dining Room': {
        'west': 'Hall',
    },
    'Garage': {
        'east': 'Kitchen'
    }
}