import React, { useState } from 'react';
import { ChevronRight, CheckCircle, Phone, Mail, MapPin, Clock, Award, Shield, Users, TrendingUp, FileText, Heart } from 'lucide-react';

const SurplusRecoveryWebsite = () => {
  const [currentPage, setCurrentPage] = useState('home');
  const [testimonialIndex, setTestimonialIndex] = useState(0);

  const navigation = [
    { id: 'home', label: 'Home' },
    { id: 'about', label: 'About' },
    { id: 'services', label: 'Services' },
    { id: 'process', label: 'The Process' },
    { id: 'testimonials', label: 'Testimonials' },
    { id: 'resources', label: 'Resources' },
    { id: 'contact', label: 'Contact' }
  ];

  const testimonials = [
    {
      name: "Margaret Thompson",
      role: "Estate Beneficiary",
      content: "I had no idea there were surplus funds from my late mother's property. This team recovered over $47,000 that I never knew existed.",
      amount: "$47,000"
    },
    {
      name: "David Chen",
      role: "Property Owner",
      content: "After a tax sale, I thought everything was lost. The team identified $32,500 in surplus funds and handled every detail.",
      amount: "$32,500"
    },
    {
      name: "Sarah Martinez",
      role: "Foreclosure Survivor",
      content: "Going through foreclosure was devastating, but discovering surplus funds gave me hope. They recovered $28,000.",
      amount: "$28,000"
    },
    {
      name: "Robert Williams",
      role: "Heir",
      content: "This team made the surplus recovery process simple and stress-free. They recovered $55,000 for my family.",
      amount: "$55,000"
    }
  ];

  return (
    <div className="min-h-screen bg-white">
      {/* Navigation */}
      <nav className="sticky top-0 z-50 bg-white shadow-sm border-b">
        <div className="max-w-6xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <button 
              onClick={() => setCurrentPage('home')}
              className="text-2xl font-serif text-gray-800 hover:text-gray-600"
            >
              Surplus Recovery Specialist
            </button>
            <div className="flex space-x-6">
              {navigation.map((item) => (
                <button
                  key={item.id}
                  onClick={() => setCurrentPage(item.id)}
                  className={`text-sm transition-colors ${
                    currentPage === item.id 
                      ? 'font-semibold text-yellow-700' 
                      : 'text-gray-600 hover:text-gray-800'
                  }`}
                >
                  {item.label}
                </button>
              ))}
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="bg-gray-50">
        {currentPage === 'home' && (
          <div>
            <section className="py-32 px-6 bg-gradient-to-b from-yellow-50 to-white">
              <div className="max-w-6xl mx-auto text-center">
                <div className="h-1 w-32 mx-auto mb-6 bg-yellow-200"></div>
                <h1 className="text-6xl md:text-7xl font-serif mb-8 text-gray-800">
                  Your Story. Your Assets.<br />
                  Our Commitment.
                </h1>
                <p className="text-2xl text-gray-700 mb-10 max-w-4xl mx-auto">
                  We know you're more than just a case file. We're dedicated professionals who listen first, then apply 17 years of expertise to recover your funds.
                </p>
                <button 
                  onClick={() => setCurrentPage('contact')}
                  className="px-10 py-5 text-xl font-semibold bg-yellow-100 border-2 border-yellow-300 hover:shadow-xl transition-all"
                >
                  Book Your Consultation
                  <ChevronRight className="inline-block ml-2" />
                </button>
              </div>
            </section>

            <section className="py-24 px-6 bg-yellow-50">
              <div className="max-w-6xl mx-auto">
                <h2 className="text-5xl font-serif text-center mb-20 text-gray-800">Why Choose Us</h2>
                <div className="grid md:grid-cols-3 gap-10">
                  <div className="text-center p-10 bg-white rounded-lg shadow-md">
                    <Award className="w-16 h-16 mx-auto mb-6 text-yellow-600" />
                    <h3 className="text-2xl font-semibold mb-4 text-gray-800">17 Years Experience</h3>
                    <p className="text-gray-600 text-lg">Proven track record of successful recoveries across all 50 states.</p>
                  </div>
                  <div className="text-center p-10 bg-white rounded-lg shadow-md">
                    <Shield className="w-16 h-16 mx-auto mb-6 text-yellow-600" />
                    <h3 className="text-2xl font-semibold mb-4 text-gray-800">100% Compliance</h3>
                    <p className="text-gray-600 text-lg">Full adherence to federal and state regulations.</p>
                  </div>
                  <div className="text-center p-10 bg-white rounded-lg shadow-md">
                    <Heart className="w-16 h-16 mx-auto mb-6 text-yellow-600" />
                    <h3 className="text-2xl font-semibold mb-4 text-gray-800">Client-First Approach</h3>
                    <p className="text-gray-600 text-lg">Your story matters. Personalized attention throughout.</p>
                  </div>
                </div>
              </div>
            </section>

            <section className="py-24 px-6 bg-white">
              <div className="max-w-6xl mx-auto text-center">
                <h2 className="text-5xl font-serif mb-16 text-gray-800">Trusted by Thousands</h2>
                <div className="grid md:grid-cols-4 gap-10">
                  <div>
                    <div className="text-6xl font-serif mb-3 text-yellow-700">$12M+</div>
                    <div className="text-gray-600 text-lg">Recovered for Clients</div>
                  </div>
                  <div>
                    <div className="text-6xl font-serif mb-3 text-yellow-700">2,500+</div>
                    <div className="text-gray-600 text-lg">Successful Cases</div>
                  </div>
                  <div>
                    <div className="text-6xl font-serif mb-3 text-yellow-700">98%</div>
                    <div className="text-gray-600 text-lg">Client Satisfaction</div>
                  </div>
                  <div>
                    <div className="text-6xl font-serif mb-3 text-yellow-700">50</div>
                    <div className="text-gray-600 text-lg">States Served</div>
                  </div>
                </div>
              </div>
            </section>
          </div>
        )}

        {currentPage === 'about' && (
          <div className="py-20 px-6">
            <div className="max-w-4xl mx-auto">
              <div className="text-center mb-16">
                <div className="h-1 w-24 mx-auto mb-6 bg-yellow-200"></div>
                <h1 className="text-5xl font-serif mb-6 text-gray-800">Our Story</h1>
                <p className="text-xl text-gray-600">Building trust through expertise and compassion</p>
              </div>

              <div className="mb-16 space-y-6 text-lg text-gray-700">
                <p>
                  Founded in 2008, Surplus Recovery Specialists emerged from a simple but powerful belief: every person deserves access to funds that are rightfully theirs.
                </p>
                <p>
                  Our journey began when our founder discovered thousands of dollars in unclaimed surplus funds from a family member's estate—money that had been sitting in government accounts, unknown and unclaimed.
                </p>
                <p>
                  Today, we're proud to have recovered over $12 million for more than 2,500 clients across all 50 states.
                </p>
              </div>

              <div className="mb-16 p-8 rounded-lg bg-yellow-50">
                <h2 className="text-3xl font-serif mb-6 text-gray-800">Our Mission & Values</h2>
                <div className="grid md:grid-cols-2 gap-6">
                  <div className="flex items-start">
                    <CheckCircle className="w-5 h-5 mr-3 mt-1 text-yellow-600 flex-shrink-0" />
                    <div>
                      <h3 className="font-semibold mb-2 text-gray-800">Integrity First</h3>
                      <p className="text-gray-600">Complete transparency and honesty in every interaction.</p>
                    </div>
                  </div>
                  <div className="flex items-start">
                    <CheckCircle className="w-5 h-5 mr-3 mt-1 text-yellow-600 flex-shrink-0" />
                    <div>
                      <h3 className="font-semibold mb-2 text-gray-800">Client Advocacy</h3>
                      <p className="text-gray-600">Your interests are our priority.</p>
                    </div>
                  </div>
                  <div className="flex items-start">
                    <CheckCircle className="w-5 h-5 mr-3 mt-1 text-yellow-600 flex-shrink-0" />
                    <div>
                      <h3 className="font-semibold mb-2 text-gray-800">Expert Excellence</h3>
                      <p className="text-gray-600">Continuous education and legal expertise.</p>
                    </div>
                  </div>
                  <div className="flex items-start">
                    <CheckCircle className="w-5 h-5 mr-3 mt-1 text-yellow-600 flex-shrink-0" />
                    <div>
                      <h3 className="font-semibold mb-2 text-gray-800">Compassionate Care</h3>
                      <p className="text-gray-600">Understanding the emotional aspects of recovery.</p>
                    </div>
                  </div>
                </div>
              </div>

              <div className="text-center">
                <h2 className="text-3xl font-serif mb-8 text-gray-800">Leadership Team</h2>
                <div className="bg-white p-8 rounded-lg shadow-sm inline-block">
                  <div className="w-32 h-32 mx-auto mb-4 rounded-full bg-gray-200"></div>
                  <h3 className="text-2xl font-semibold mb-2 text-gray-800">Keith Richardson</h3>
                  <p className="text-gray-600 mb-4">Founder & Chief Recovery Officer</p>
                  <p className="text-gray-700 max-w-2xl">
                    With 20+ years in financial recovery and estate law, Keith founded Surplus Recovery Specialists to provide ethical, client-focused services.
                  </p>
                </div>
              </div>
            </div>
          </div>
        )}

        {currentPage === 'services' && (
          <div className="py-20 px-6">
            <div className="max-w-6xl mx-auto">
              <div className="text-center mb-16">
                <div className="h-1 w-24 mx-auto mb-6 bg-yellow-200"></div>
                <h1 className="text-5xl font-serif mb-6 text-gray-800">Our Services</h1>
                <p className="text-xl text-gray-600">Comprehensive surplus recovery solutions</p>
              </div>

              <div className="grid md:grid-cols-3 gap-8">
                <div className="bg-white p-8 rounded-lg shadow-sm">
                  <TrendingUp className="w-8 h-8 mb-4 text-yellow-600" />
                  <h3 className="text-2xl font-semibold mb-3 text-gray-800">Asset Recovery</h3>
                  <p className="text-gray-600">Comprehensive identification and recovery of overlooked surplus funds.</p>
                </div>
                <div className="bg-white p-8 rounded-lg shadow-sm">
                  <Shield className="w-8 h-8 mb-4 text-yellow-600" />
                  <h3 className="text-2xl font-semibold mb-3 text-gray-800">Legal Compliance</h3>
                  <p className="text-gray-600">Navigate complex state and federal regulations with our expert team.</p>
                </div>
                <div className="bg-white p-8 rounded-lg shadow-sm">
                  <FileText className="w-8 h-8 mb-4 text-yellow-600" />
                  <h3 className="text-2xl font-semibold mb-3 text-gray-800">Claims Filing</h3>
                  <p className="text-gray-600">Expedited filing and processing with meticulous attention to detail.</p>
                </div>
                <div className="bg-white p-8 rounded-lg shadow-sm">
                  <Award className="w-8 h-8 mb-4 text-yellow-600" />
                  <h3 className="text-2xl font-semibold mb-3 text-gray-800">Financial Analysis</h3>
                  <p className="text-gray-600">Thorough audit and analysis of public records.</p>
                </div>
                <div className="bg-white p-8 rounded-lg shadow-sm">
                  <Users className="w-8 h-8 mb-4 text-yellow-600" />
                  <h3 className="text-2xl font-semibold mb-3 text-gray-800">Client Advocacy</h3>
                  <p className="text-gray-600">Dedicated representation throughout the entire recovery process.</p>
                </div>
                <div className="bg-white p-8 rounded-lg shadow-sm">
                  <Heart className="w-8 h-8 mb-4 text-yellow-600" />
                  <h3 className="text-2xl font-semibold mb-3 text-gray-800">Distribution Support</h3>
                  <p className="text-gray-600">Seamless coordination of fund distribution.</p>
                </div>
              </div>
            </div>
          </div>
        )}

        {currentPage === 'process' && (
          <div className="py-20 px-6">
            <div className="max-w-7xl mx-auto">
              <div className="text-center mb-20">
                <div className="h-1 w-24 mx-auto mb-6 bg-yellow-200"></div>
                <h1 className="text-6xl font-serif mb-6 text-gray-800">The Process</h1>
                <p className="text-2xl text-gray-600">A proven four-step journey</p>
              </div>

              <div className="space-y-24">
                {[
                  { num: "1", title: "Discovery", subtitle: "Identifying overlooked assets", desc: "We conduct comprehensive audits of public records to identify surplus funds." },
                  { num: "2", title: "Legal Review", subtitle: "Navigating compliance", desc: "Our legal team reviews all regulations to ensure your claim meets requirements." },
                  { num: "3", title: "Filing", subtitle: "Expediting your claim", desc: "We prepare and file all necessary documentation with meticulous attention to detail." },
                  { num: "4", title: "Success", subtitle: "Realizing your return", desc: "We coordinate the distribution of your recovered funds with transparency." }
                ].map((step, idx) => (
                  <div key={idx} className={`grid md:grid-cols-2 gap-12 items-center ${idx % 2 === 1 ? 'md:flex-row-reverse' : ''}`}>
                    <div className={idx % 2 === 1 ? 'md:order-2' : ''}>
                      <div className="relative rounded-lg overflow-hidden shadow-2xl bg-gradient-to-br from-yellow-50 to-gray-100 aspect-video"></div>
                    </div>
                    <div className={idx % 2 === 1 ? 'md:order-1' : ''}>
                      <div className="inline-block px-4 py-2 rounded-full text-sm font-semibold bg-yellow-100 text-yellow-800 mb-4">
                        STEP {step.num}
                      </div>
                      <h2 className="text-5xl font-serif mb-3 text-gray-800">{step.title}</h2>
                      <p className="text-xl font-semibold text-yellow-700 mb-6">{step.subtitle}</p>
                      <p className="text-lg text-gray-700 leading-relaxed">{step.desc}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {currentPage === 'testimonials' && (
          <div className="py-20 px-6">
            <div className="max-w-6xl mx-auto">
              <div className="text-center mb-16">
                <div className="h-1 w-24 mx-auto mb-6 bg-yellow-200"></div>
                <h1 className="text-5xl font-serif mb-6 text-gray-800">Client Testimonials</h1>
                <p className="text-xl text-gray-600">Real stories from real people</p>
              </div>

              <div className="mb-16 bg-white p-12 rounded-lg shadow-md max-w-4xl mx-auto">
                <div className="text-6xl mb-6 text-yellow-100">"</div>
                <p className="text-xl text-gray-700 mb-8">{testimonials[testimonialIndex].content}</p>
                <div className="flex items-center justify-between">
                  <div>
                    <div className="font-semibold text-lg text-gray-800">{testimonials[testimonialIndex].name}</div>
                    <div className="text-gray-600">{testimonials[testimonialIndex].role}</div>
                    <div className="text-2xl font-serif mt-2 text-yellow-700">{testimonials[testimonialIndex].amount} recovered</div>
                  </div>
                  <div className="flex gap-2">
                    {testimonials.map((_, index) => (
                      <button
                        key={index}
                        onClick={() => setTestimonialIndex(index)}
                        className={`w-3 h-3 rounded-full ${index === testimonialIndex ? 'bg-yellow-600' : 'bg-yellow-200'}`}
                      />
                    ))}
                  </div>
                </div>
              </div>

              <div className="grid md:grid-cols-2 gap-8">
                {testimonials.map((testimonial, index) => (
                  <div key={index} className="bg-white p-8 rounded-lg shadow-sm">
                    <div className="text-4xl mb-4 text-yellow-100">"</div>
                    <p className="text-gray-700 mb-6">{testimonial.content}</p>
                    <div className="border-t border-yellow-100 pt-4">
                      <div className="font-semibold text-gray-800">{testimonial.name}</div>
                      <div className="text-sm text-gray-600">{testimonial.role}</div>
                      <div className="text-lg font-serif mt-2 text-yellow-700">{testimonial.amount} recovered</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {currentPage === 'resources' && (
          <div className="py-20 px-6">
            <div className="max-w-6xl mx-auto">
              <div className="text-center mb-16">
                <div className="h-1 w-24 mx-auto mb-6 bg-yellow-200"></div>
                <h1 className="text-5xl font-serif mb-6 text-gray-800">Resources & Insights</h1>
                <p className="text-xl text-gray-600">Expert guidance on surplus recovery</p>
              </div>

              <div className="bg-white rounded-lg shadow-md overflow-hidden mb-16">
                <div className="h-64 bg-yellow-50"></div>
                <div className="p-12">
                  <div className="text-sm font-semibold mb-3 text-yellow-700">FEATURED ARTICLE</div>
                  <h2 className="text-4xl font-serif mb-4 text-gray-800">Understanding Your Rights to Surplus Funds</h2>
                  <p className="text-lg text-gray-600 mb-6">
                    Learn about the legal framework that protects your right to recover surplus funds from property sales.
                  </p>
                  <button className="font-semibold text-yellow-700 hover:underline">Read Full Article →</button>
                </div>
              </div>
            </div>
          </div>
        )}

        {currentPage === 'contact' && (
          <div className="py-20 px-6">
            <div className="max-w-6xl mx-auto">
              <div className="text-center mb-16">
                <div className="h-1 w-24 mx-auto mb-6 bg-yellow-200"></div>
                <h1 className="text-5xl font-serif mb-6 text-gray-800">Contact Us</h1>
                <p className="text-xl text-gray-600">Let's start your recovery journey</p>
              </div>

              <div className="grid md:grid-cols-2 gap-12">
                <div>
                  <h2 className="text-3xl font-serif mb-6 text-gray-800">Get In Touch</h2>
                  <div className="space-y-6">
                    <div className="flex items-start">
                      <Phone className="w-6 h-6 mr-4 mt-1 text-yellow-600" />
                      <div>
                        <h3 className="font-semibold mb-1">Phone</h3>
                        <p className="text-gray-600">1-800-SURPLUS (787-7587)</p>
                      </div>
                    </div>
                    <div className="flex items-start">
                      <Mail className="w-6 h-6 mr-4 mt-1 text-yellow-600" />
                      <div>
                        <h3 className="font-semibold mb-1">Email</h3>
                        <p className="text-gray-600">recovery@surplusspecialists.com</p>
                      </div>
                    </div>
                    <div className="flex items-start">
                      <MapPin className="w-6 h-6 mr-4 mt-1 text-yellow-600" />
                      <div>
                        <h3 className="font-semibold mb-1">Office</h3>
                        <p className="text-gray-600">123 Financial Plaza, Suite 500<br />Las Vegas, NV 89101</p>
                      </div>
                    </div>
                  </div>
                </div>

                <div className="bg-white p-8 rounded-lg shadow-md">
                  <h2 className="text-2xl font-serif mb-6 text-gray-800">Request a Free Consultation</h2>
                  <div className="space-y-4">
                    <input type="text" placeholder="Full Name" className="w-full px-4 py-3 border-2 border-yellow-200 rounded-md" />
                    <input type="email" placeholder="Email Address" className="w-full px-4 py-3 border-2 border-yellow-200 rounded-md" />
                    <input type="tel" placeholder="Phone Number" className="w-full px-4 py-3 border-2 border-yellow-200 rounded-md" />
                    <textarea rows="4" placeholder="Tell us about your situation" className="w-full px-4 py-3 border-2 border-yellow-200 rounded-md"></textarea>
                    <button className="w-full py-4 text-lg bg-yellow-100 border-2 border-yellow-300 hover:shadow-lg transition-all">
                      Submit Request
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="py-12 px-6 bg-yellow-50 border-t">
        <div className="max-w-6xl mx-auto">
          <div className="grid md:grid-cols-4 gap-8 mb-8">
            <div>
              <h3 className="text-xl font-serif mb-4 text-gray-800">Surplus Recovery Specialist</h3>
              <p className="text-gray-600 text-sm">Dedicated to recovering your rightful funds with integrity and expertise.</p>
            </div>
            <div>
              <h4 className="font-semibold mb-3 text-gray-800">Quick Links</h4>
              <div className="space-y-2">
                {navigation.map((item) => (
                  <button key={item.id} onClick={() => setCurrentPage(item.id)} className="block text-gray-600 hover:text-gray-800 text-sm">
                    {item.label}
                  </button>
                ))}
              </div>
            </div>
            <div>
              <h4 className="font-semibold mb-3 text-gray-800">Services</h4>
              <p className="text-sm text-gray-600">Foreclosure Surplus Recovery</p>
              <p className="text-sm text-gray-600">Tax Sale Surplus Recovery</p>
              <p className="text-sm text-gray-600">Estate Fund Recovery</p>
            </div>
            <div>
              <h4 className="font-semibold mb-3 text-gray-800">Contact</h4>
              <p className="text-sm text-gray-600">1-800-SURPLUS</p>
              <p className="text-sm text-gray-600">Las Vegas, NV 89101</p>
            </div>
          </div>
          <div className="border-t border-yellow-200 pt-8 text-center text-sm text-gray-500">
            <p>&copy; 2025 Surplus Recovery Specialists. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default SurplusRecoveryWebsite;